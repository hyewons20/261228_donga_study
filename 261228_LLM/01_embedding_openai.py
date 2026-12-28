
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini",  temperature=0)
# embeddings = OpenAIEmbeddings(model='text-embedding-3-large')  # 3072 차원
# embeddings = OpenAIEmbeddings(model='text-embedding-3-small')    # 1536차원
embeddings=OpenAIEmbeddings() # 모델을 생략하면 기본 Small 1536 차원으로 인식

texts = ['coffee 커피', '홍길동', "ice coffee ice cake 아이스크림"]
vectors = embeddings.embed_documents(texts)

for i, vec in  enumerate(vectors):
  print(f"텍스트 {i+1}: {texts[i]}")
  print(f"벡터길이: {len(vec)}")
  # print(f"벡터확인: {vec}") 
  print(f"벡터확인: {vec[:5]}")
  print()

