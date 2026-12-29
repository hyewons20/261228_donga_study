import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image

# (.venv) ~~~> streamlit run test04.py

# st.set_page_config()는 다른 st 명령보다 먼저 실행
st.set_page_config(page_title="고길동 컴퍼니", page_icon="☘️")

# ===== 회사 정보 (예시 내용이므로 실제 정보로 수정하세요) =====
COMPANY = "고길동 컴퍼니"
CEO = "고길동"

HISTORY = [  # (연도, 내용) 최신순
    ("2026", "AI 챗봇 서비스 출시"),
    ("2024", "데이터 분석 사업부 신설"),
    ("2022", "본사 확장 이전"),
    ("2020", f"{COMPANY} 설립"),
]


# ===== 회사 소개 화면 =====
def page_greeting():
    st.header(f"☘️ {COMPANY} ☘️")
    image = Image.open('./images/main_4.jpg')
    image = image.resize((650, 250))
    st.image(image)

    st.subheader("인사말")
    st.write(f"안녕하십니까? {COMPANY} 홈페이지를 찾아주신 여러분, 진심으로 환영합니다.")
    st.write("저희는 고객의 목소리에 귀 기울이며, 누구나 쉽게 쓸 수 있는 서비스를 만들기 위해 노력하고 있습니다.")
    st.write("앞으로도 변함없는 관심과 성원을 부탁드립니다. 감사합니다.")
    st.write(f"**{COMPANY} 대표 {CEO}**")


def page_history():
    st.header("📜 회사연혁")
    for year, content in HISTORY:
        col1, col2 = st.columns([1, 4])
        col1.subheader(year)
        col2.write(content)
        st.divider()


def page_guide():
    st.header("📢 이용안내")
    st.info("왼쪽 사이드바에서 메뉴를 선택하면 해당 화면으로 이동합니다.")
    st.markdown("""
- **인사말 / 회사연혁** : 회사 소개
- **정보입력** : 이름, 나이, 메시지 입력과 파일 업로드
- **항목선택** : 체크박스, 라디오, 셀렉트박스 등 선택
- **동영상** : 동영상 재생
- **데이터** : JSON, 주가 지표, 지도 보기
""")
    st.warning("다른 메뉴로 이동하면 입력하거나 선택한 내용은 초기화됩니다.")


# ===== 위젯 실습 화면 =====
def page_input():
    st.header("✏️ 정보입력")
    name = st.text_input("이름을 입력하세요")
    st.write(f"입력된 이름 : {name}")  # st.write()웹화면출력  print()콘솔터미널출력

    age1 = st.text_input("나이를 입력하세요")
    st.write(f"입력된 나이 : {age1}")

    age = st.number_input("나이를 입력하세요", min_value=1, max_value=100, step=1)
    st.write(f"입력된 나이: {age}")

    message = st.text_area("메시지를 입력하세요(ctrl+enter)")
    st.write(f"입력된 메시지:\n{message}")
    st.divider()

    # file업로드
    upload_file = st.file_uploader('파일 업로드 하세요')
    if upload_file is not None:
        st.write('업로드된 파일:', upload_file.name)
    st.divider()

    st.button('저장처리 st.button')
    st.success("작업 완료 st.success")
    st.warning("이 작업은 주의가 필요합니다. st.warning")
    st.success("작업이 성공적으로 완료되었습니다! st.success")
    # st.balloons()  # 축하 애니메이션


def page_select():
    st.header("✅ 항목선택")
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


def page_media():
    st.header("🎬 동영상")
    st.video("./images/scuba.mp4")

    tab1, tab2, tab3 = st.tabs(['rest', 'flower','iris'])
    with tab1:
        st.header("힐링휴식")
        image = Image.open("./images/a1.png")
        image = image.resize((500, 250))
        st.image(image)

    with tab2:
        st.header("튤립")
        image = Image.open("./images/tulips.png")
        image = image.resize((500, 250))
        st.image(image)

    with tab3:
        st.header("iris")
        image = Image.open("./images/hydran.png")
        image = image.resize((500, 250))
        st.image(image)


def page_data():
    st.header("📊 데이터")
    st.json({"이름": "고희동", "나이": 27, "거주지": "쌍문동"})
    st.divider()

    st.metric(label="LG전자", value="78,000원", delta="2.12%")
    st.metric(label="현대차", value="150,000원", delta="-1.25%")
    st.divider()

    df = pd.DataFrame(
        np.random.randn(500, 2) / [50, 50] + [37.76, -122.4],  # 샌프란시스코 주변 랜덤 좌표
        columns=["lat", "lon"],
    )
    st.map(df)


# ===== 왼쪽 사이드바 =====
MENU = {  # 메뉴이름: 실행할 함수
    "인사말": page_greeting,
    "회사연혁": page_history,
    "이용안내": page_guide,
    "정보입력": page_input,
    "항목선택": page_select,
    "동영상": page_media,
    "데이터": page_data,
}

with st.sidebar:
    st.title(f"☘️ {COMPANY}")
    st.write("방문해 주셔서 감사합니다. 원하시는 메뉴를 선택하세요.")
    menu = st.radio("메뉴", list(MENU))
    st.divider()
    st.caption("처음 오셨다면 '이용안내'를 먼저 확인해 주세요.")

MENU[menu]()  # 선택한 메뉴의 함수 실행


#홈페이지에서 추가 함수 부분 확인 하고 사용 하면됨 
#https://streamlit.io/