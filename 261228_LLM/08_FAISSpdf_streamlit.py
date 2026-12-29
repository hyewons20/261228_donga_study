# PDF 업로드 -> FAISS 검색 -> 답변 (RAG) 웹 화면
# 실행: streamlit run 08_FAISSpdf_streamlit.py
import html
import os
import tempfile

import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# layout="centered": 내용을 화면 중앙에 배치
st.set_page_config(page_title="PDF 문서 질문하기", page_icon="📄", layout="centered")

# 결과 글자 크기 14px (key="result" 컨테이너 안에만 적용)
st.markdown("""
<style>
.st-key-result p, .st-key-result li, .st-key-result td, .st-key-result th { font-size: 14px; line-height: 1.7; }
.raw-text { font-size: 14px; line-height: 1.7; white-space: pre-wrap; }
</style>
""", unsafe_allow_html=True)


# 같은 PDF는 다시 임베딩하지 않도록 캐시에 보관
@st.cache_resource(show_spinner="PDF를 읽고 있습니다...", max_entries=3)
def build_vectorstore(pdf_bytes):
    # PyPDFLoader는 파일 경로가 필요해서 임시 파일로 저장 후 읽고 삭제
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(pdf_bytes)
    try:
        pages = PyPDFLoader(tmp.name).load()
    finally:
        os.remove(tmp.name)

    splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    docs = splitter.split_documents(pages)
    if not docs:
        raise ValueError("PDF에서 글자를 찾지 못했습니다. 스캔한 이미지 PDF일 수 있습니다.")

    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    return FAISS.from_documents(docs, embeddings), pages, len(docs)


def ask(vectorstore, question):
    found_docs = vectorstore.as_retriever(search_kwargs={"k": 3}).invoke(question)
    context = "\n\n".join(doc.page_content for doc in found_docs)
    prompt = ChatPromptTemplate.from_messages([
        ("system", "다음 문서 내용을 근거로만 답변합니다. 문서에 없으면 '문서 근거가 부족합니다'라고 답변합니다."),
        ("human", "질문: {question}\n\n문서:\n{context}"),
    ])
    chain = prompt | ChatOpenAI(model="gpt-4o-mini", temperature=0.2) | StrOutputParser()
    return chain.invoke({"question": question, "context": context}), found_docs


# PDF 원문을 줄바꿈과 기호 그대로 보여주기
def show_raw_text(text):
    st.html(f'<div class="raw-text">{html.escape(text)}</div>')


# ---------- 왼쪽 사이드바: 파일 업로드 ----------
with st.sidebar:
    st.header("📁 문서 업로드")
    uploaded = st.file_uploader("PDF 파일을 선택하세요", type="pdf")

st.title("📄 PDF 문서 질문하기")

if uploaded is None:
    st.info("왼쪽 사이드바에서 PDF 파일을 업로드하세요.")
    st.stop()

try:
    vectorstore, pages, chunk_count = build_vectorstore(uploaded.getvalue())
except Exception as e:
    st.error(f"PDF를 처리하지 못했습니다: {e}")
    st.stop()

with st.sidebar:
    st.success("문서 준비 완료")
    st.caption(f"{uploaded.name} · {len(pages)}페이지 · 청크 {chunk_count}개")

# 다른 파일을 올리면 이전 답변 지우기
if st.session_state.get("file_id") != uploaded.file_id:
    st.session_state.file_id = uploaded.file_id
    st.session_state.result = None

# ---------- 화면 중앙: 질문과 결과 ----------
with st.form("question_form"):
    question = st.text_input("질문", placeholder="예: 그룹 레슨 취소 규정 알려줘")
    submitted = st.form_submit_button("질문하기", type="primary")

if submitted:
    if not question.strip():
        st.warning("질문을 입력하세요.")
    else:
        try:
            with st.spinner("답변을 만들고 있습니다..."):
                answer, found_docs = ask(vectorstore, question)
            st.session_state.result = (question, answer, found_docs)
        except Exception as e:
            st.session_state.result = None
            st.error(f"답변을 만들지 못했습니다: {e}")

if st.session_state.result:
    asked, answer, found_docs = st.session_state.result
    with st.container(key="result", border=True):
        tab_answer, tab_source, tab_pdf = st.tabs(["💬 답변", "🔎 참고 내용", "📖 문서 원문"])

        with tab_answer:
            st.markdown(f"**질문: {asked}**")
            # ~ 와 $ 가 취소선/수식으로 바뀌지 않게 처리
            st.markdown(answer.replace("~", "\\~").replace("$", "\\$"))

        with tab_source:
            st.markdown("답변의 근거로 사용한 부분입니다.")
            for i, doc in enumerate(found_docs):
                with st.expander(f"참고 {i+1} · {doc.metadata['page'] + 1}페이지", expanded=(i == 0)):
                    show_raw_text(doc.page_content)

        with tab_pdf:
            page_no = st.selectbox("페이지", range(1, len(pages) + 1))
            show_raw_text(pages[page_no - 1].page_content)
