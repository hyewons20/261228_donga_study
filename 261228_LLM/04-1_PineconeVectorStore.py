import os
import time
import warnings

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pinecone import Pinecone, ServerlessSpec

warnings.filterwarnings("ignore", message=".*langchain-community.*", category=DeprecationWarning)
from langchain_community.document_loaders import PyPDFLoader

# 1. 환경 변수 로드 및 필수 키 검증 (.env의 PINECONE_API_KEY, PINECONE_INDEX_NAME 등)
load_dotenv(override=True)

pc_api_key = os.getenv("PINECONE_API_KEY")
pc_index_name = os.getenv("PINECONE_INDEX_NAME", "donga-class-5")
openai_api_key = os.getenv("OPENAI_API_KEY")

if not pc_api_key:
    raise ValueError(".env 파일에 PINECONE_API_KEY가 설정되어 있지 않습니다.")
if not openai_api_key:
    raise ValueError(".env 파일에 OPENAI_API_KEY가 설정되어 있지 않습니다.")

EMBEDDING_DIM = 1024

# 2. Pinecone 클라이언트 연결 및 클래식 벡터 인덱스 확인/생성
pc = Pinecone(api_key=pc_api_key)

if not pc.has_index(pc_index_name):
    print(f"Pinecone 인덱스 '{pc_index_name}'가 없어 새로 생성합니다...")
    pc.create_index(
        name=pc_index_name,
        dimension=EMBEDDING_DIM,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )
    while not pc.describe_index(pc_index_name).status.get("ready"):
        time.sleep(1)

index_info = pc.describe_index(pc_index_name)
if index_info.dimension != EMBEDDING_DIM:
    raise ValueError(
        f"인덱스 '{pc_index_name}' 차원({index_info.dimension})이 "
        f"임베딩 차원({EMBEDDING_DIM})과 일치하지 않습니다."
    )

index = pc.Index(pc_index_name)
print(f"Pinecone 인덱스 연결 완료: {pc_index_name} (dimension={index_info.dimension}, metric={index_info.metric})")

# 3. PDF 문서 로드 및 청크 분할 (페이지 메타데이터 유지)
pdf_path = "data/sample.pdf"
if not os.path.exists(pdf_path):
    raise FileNotFoundError(f"{pdf_path} 파일이 존재하지 않습니다.")

loader = PyPDFLoader(pdf_path)
documents = loader.load()

splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=30)
split_docs = splitter.split_documents(documents)
print(f"PDF 로드 완료: {len(documents)}페이지 -> {len(split_docs)}개 청크 분할")

# 4. 임베딩 모델 설정 (Pinecone 인덱스 차원 1024에 맞춤)
embeddings = OpenAIEmbeddings(model="text-embedding-3-small", dimensions=EMBEDDING_DIM)

# 5. Pinecone VectorStore 생성 및 문서 업서트 (고정 ID로 재실행 시 중복 방지)
vectorstore = PineconeVectorStore(index=index, embedding=embeddings)

doc_prefix = os.path.splitext(os.path.basename(pdf_path))[0]
chunk_ids = [f"{doc_prefix}_chunk_{i}" for i in range(len(split_docs))]
vectorstore.add_documents(documents=split_docs, ids=chunk_ids)

# 업서트 직후 인덱스 반영 대기 (최초 인덱싱 시 검색 누락 방지)
for _ in range(10):
    stats = index.describe_index_stats()
    ns_count = stats.get("namespaces", {}).get("", {}).get("vector_count", 0)
    if ns_count >= len(split_docs):
        break
    time.sleep(1)

ns_count = index.describe_index_stats().get("namespaces", {}).get("", {}).get("vector_count", 0)
print(f"업서트 완료: 기본 네임스페이스 벡터 수 = {ns_count}\n")

# 6. Retriever 설정 (MMR) 및 검색
retriever_mmr = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 3, "fetch_k": 10, "lambda_mult": 0.7},
)

query = "환불 규정"
docs_mmr = retriever_mmr.invoke(query)

print(f"질의: '{query}' (MMR 검색 결과 {len(docs_mmr)}건)\n")
for i, doc in enumerate(docs_mmr, start=1):
    page = doc.metadata.get("page_label", doc.metadata.get("page", "-"))
    print(f"------ Pinecone 결과 {i} (p.{page}) ------")
    print(doc.page_content)
    print()

