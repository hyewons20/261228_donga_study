# 순서1] 임베딩, 벡터
# 임베딩(Embedding) : 텍스트·이미지·오디오 등 비정형 데이터를 고차원 숫자 배열로 변환
# 임베딩 벡터 (Embedding Vector) : 임베딩 모델을 통과해 최종 출력된 밀집 실수 배열
# 벡터 (Vector) : 크기와 방향을 갖는 수학적 객체 즉  숫자의 배열 

from langchain_ollama import ChatOllama
from langchain_ollama import OllamaEmbeddings
from dotenv import load_dotenv
load_dotenv()

model = ChatOllama(model="gemma4:e2b",  temperature=0)
embeddings = OllamaEmbeddings(model='embeddinggemma-2:270m')  # 3072 차원
# embeddings = OpenAIEmbeddings(model='text-embedding-3-small')    # 1536차원

texts = ['coffee 커피', '홍길동', "ice coffee ice cake 아이스크림"]
vectors = embeddings.embed_documents(texts)

for i, vec in  enumerate(vectors):
  print(f"텍스트 {i+1}: {texts[i]}")
  print(f"벡터길이: {len(vec)}")
  # print(f"벡터확인: {vec}") 
  print(f"벡터확인: {vec[:5]}")
  print()

#데이터 베이스 DB 조회= 추출 , 빵 모닝빵, 모과빵 밀가루는 검색이안됨,
#랭체인 RAG 이용 하면 빵검색 유사도 - 쨈, 나이프,쟁반,밀가루,
#해약, 손해, 문서의 약관검색 랭체인의 RAG 이용
#FAISS (페이스북 기반?), pinecone() chromaDB(로컬에저장)