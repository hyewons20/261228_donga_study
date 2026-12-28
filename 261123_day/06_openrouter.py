# https://openrouter.ai/ 사이트 openrouter사용예제 
from langchain_ollama  import ChatOllama
from langchain_openai  import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
import os

# .env파일 로드
from dotenv import load_dotenv
load_dotenv()

#1 모델기술
# model = ChatOllama(model='gemma4:latest') local
# model = ChatOpenAI(model='gpt-4o-mini')   전형적인 openapi

api_key = os.getenv('OPENROUTER_API_KEY')
model = ChatOpenAI(
  # model='openai/gpt-oss-20b:free',   
  # model='google/gemma-4-26b-a4b-it:free',   # 무료지만 429(혼잡) 자주 발생
  model='google/gemini-2.5-flash-lite',          # 유료(매우 저렴), 크레딧 필요
  openai_api_key=api_key, 
  openai_api_base='https://openrouter.ai/api/v1'
)

#2 프롬프트 템플릿
prompt = ChatPromptTemplate([
   ("system", "당신은 친절하고 전문적인 인공지능 AI선생님이야. 사용자의 질문에 한국어로 친절히 답해주세요."),
   ("user", "{ask}에 대해서 설명해줘")
  ])

#3 LCEL언어지원  | 연결
print('OpenRouter사용  test')
chain = prompt | model | StrOutputParser()
result = chain.invoke({'ask':'야수와미녀'}) 
print(result)


"""                             
ModuleNotFoundError: No module named 'langchain_ollama'  #나중에 다시 공부합니다
pip install langchain_ollama

ModuleNotFoundError: No module named 'langchain_openai'
pip install langchain_openai

ModuleNotFoundError: No module named 'dotenv'
pip install dotenv
"""

