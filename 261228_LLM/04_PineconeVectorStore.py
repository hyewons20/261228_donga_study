from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_pinecone import PineconeVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
import os

# 1. 환경 변수 로드및 pdf문서 로드 (PINECONE_API_KEY, PINECONE_INDEX_NAME 등)
load_dotenv()
pc_index_name = os.getenv("PINECONE_INDEX_NAME", "donga-class-4")

pdf_path = "data/sample.pdf"
if not os.path.exists(pdf_path):
    raise FileNotFoundError(f"{pdf_path} 파일이 존재하지 않습니다.") # raise키워드는 try : ~ except 대신해서 편하게 사용

loader = PyPDFLoader(pdf_path)
documents = loader.load()
print(documents) # pdf문서 로드열기 성공 
print()

# 2. 청크지정 
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=30)

all_texts = []
for doc in documents:
    chunks = splitter.split_text(doc.page_content)
    all_texts.extend(chunks)  

# 3. 임베딩 모델 설정 (Pinecone 인덱스 차원 1024에 맞춤)  # small는 1536 차원
# embeddings = OpenAIEmbeddings(model='text-embedding-3-small')    # 1536 차원
EMBEDDING_DIM = 1024
embeddings = OpenAIEmbeddings(model='text-embedding-3-small', dimensions=1024) 
# embeddings = OpenAIEmbeddings(model='text-embedding-3-large')  # 3072 차원
# embeddings = OpenAIEmbeddings(model='text-embedding-3-small')    # 1536차원

# 4. RAG의 Pinecone VectorStore 생성  from langchain_pinecone import PineconeVectorStore
vectorstore = PineconeVectorStore.from_texts(
    texts=all_texts,
    embedding=embeddings,
    index_name=pc_index_name
)

# 5. Retriever 설정 및 검색
retriever_mmr = vectorstore.as_retriever(  
    search_type="mmr",
    search_kwargs={"k": 3}
)

# print()
query = "환불 규정"
docs_mmr = retriever_mmr.invoke(query)
for i, doc in enumerate(docs_mmr):
    print(f"------ Pinecone 결과 {i+1} ------")
    print(doc.page_content)
    print()


print('07_PineconeVectorStore.py 복사본 Pinecone방식')