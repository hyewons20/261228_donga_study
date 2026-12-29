import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image

# (.venv) ~~~> streamlit run test03.py 

st.header('☘️header 고길동☘️')

image = Image.open('./images/main_4.jpg')
image = image.resize((650,250))
st.image(image)

name = st.text_input("이름을 입력하세요")
st.write(f"입력된 이름 : {name}") #st.write()웹화면출력  print()콘솔터미날출력

age1 = st.text_input("나이를 입력하세요")
st.write(f"입력된 나이 : {age1}") #st.write()웹화면출력  print()콘솔터미날출력

age = st.number_input("나이를 입력하세요", min_value=1, max_value=100, step=1)
st.write(f"입력된 나이: {age}")  #st.write()웹화면출력  print()콘솔터미날출력

message = st.text_area("메시지를 입력하세요(ctrl+enter)")
st.write(f"입력된 메시지:\n{message}")
st.divider()


# file업로드
upload_file = st.file_uploader('파일 업로드 하세요')
if upload_file is not None:
    st.write('업로드된 파일:', upload_file.name) 
else:
    st.write('')


agree = st.checkbox("동의합니다")
if agree:
    st.write("동의하셨습니다!")

selected_option = st.radio("옵션을 선택하세요", ("옵션 1", "옵션 2", "옵션 3"))
st.write(f"선택된 옵션: {selected_option}")

fruit = st.selectbox("과일을 선택하세요", ["사과", "바나나", "오렌지", "망고", "당근"])
st.write(f"선택한 과일: {fruit}")

planets = st.multiselect("행성을 선택하세요", ["목성", "화성", "해왕성", "수성", "토성"])
st.write(f"선택한 행성: {planets}")

rating = st.select_slider("평가를 선택하세요", ["나쁨", "보통", "좋음", "최고"])
st.write(f"선택한 평가: {rating}")
st.divider()

st.video("./images/scuba.mp4")
st.divider()

# (.venv) ~~~> streamlit run test03.py 

# DQL / 조회: SELECT ~ FROM ~ WHERE (조건에 맞는 데이터 가져오기)

# DML / 조작: INSERT INTO, UPDATE ~ SET, DELETE FROM (행 추가·수정·삭제)

# DDL / 정의: CREATE TABLE, ALTER TABLE, DROP TABLE, TRUNCATE (테이블·객체 구조 생성·변경·삭제)

# DCL / 제어: 권한 부여·회수(GRANT, REVOKE 등)

# TCL / 트랜잭션: BEGIN, COMMIT, ROLLBACK (작업 묶음 반영·취소)