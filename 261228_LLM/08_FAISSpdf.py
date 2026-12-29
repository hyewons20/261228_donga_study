# 검색 증강 생성(Retrieval-Augmented Generation)의 FAISS 방식 & LCEL  -  PDF 문서 버전
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# 어느 폴더에서 실행해도 data/sample.pdf 를 찾도록 이 파일이 있는 폴더로 이동
os.chdir(os.path.dirname(os.path.abspath(__file__)))
load_dotenv()

# 1. PDF 로드 (페이지마다 Document 1개)
pdf_path = "data/sample.pdf"
if not os.path.exists(pdf_path):
    raise FileNotFoundError(f"{pdf_path} 파일이 존재하지 않습니다.")

pages = PyPDFLoader(pdf_path).load()
print(f"PDF 로드 성공: {len(pages)}페이지")

# 2. 청크화 (split_documents 는 페이지 번호 같은 metadata 를 유지함)
splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
docs = splitter.split_documents(pages)
print(f"청크 개수: {len(docs)}")

# 3. 임베딩 + FAISS 벡터 저장소 (내 컴퓨터 메모리에 저장)
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")  # 1536 차원
vectorstore = FAISS.from_documents(documents=docs, embedding=embeddings)
print(f"벡터 개수: {vectorstore.index.ntotal}, 벡터 차원: {vectorstore.index.d}")

# 4. 검색기(Retriever): 질문과 비슷한 청크 3개
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# 5. 프롬프트 | 모델 | 출력파서 (LCEL)
prompt = ChatPromptTemplate.from_messages([
    ("system", "다음 문서 내용을 근거로만 답변합니다. 문서에 없으면 '문서 근거가 부족합니다'라고 답변합니다."),
    ("human", "질문: {question}\n\n문서:\n{context}"),
])
model = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
chain = prompt | model | StrOutputParser()

# 6. 질문 -> 검색 -> 답변
question = "그룹 레슨 취소 규정 알려줘"  # question = input("질문입력>>> ")
found_docs = retriever.invoke(question)
context = "\n\n".join(doc.page_content for doc in found_docs)
response = chain.invoke({"question": question, "context": context})

print("- " * 50)
for i, doc in enumerate(found_docs):
    print(f"[검색 결과 {i+1}] {doc.metadata['page'] + 1}페이지")
    print(doc.page_content)
    print()
print("- " * 50)
print(f"질문: {question}")
print(f"답변: {response}")
