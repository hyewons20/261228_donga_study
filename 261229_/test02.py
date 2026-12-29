import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image

# (.venv) ~~~> streamlit run test02.py 

st.title('☘️hello 나희동 타이틀☘️')
st.header('☘️hello 나희동 헤더☘️')
st.subheader('☘️hello 나희동 서브헤더☘️')
st.text('☘️hello 나희동 텍스트☘️')
st.caption('☘️hello 나희동 캡션☘️')
st.markdown('# ☘️hello 나희동 마크다운1☘️')

from pathlib import Path
BASE = Path(__file__).parent
image = Image.open(BASE / 'images/main_4.jpg')
image = image.resize((650,250))
st.image(image)

name = st.text_input("이름을 입력하세요")
st.write(f"입력된 이름 : {name}")


# age = st.number_input("나이를 입력하세요", min_value=0, max_value=100, step=1)
# st.write(f"입력된 나이: {age}")

# message = st.text_area("메시지를 입력하세요(ctrl+enter)")
# st.write(f"입력된 메시지:\n{message}")
# st.divider()

# # file업로드
# upload_file = st.file_uploader('파일 업로드 하세요')
# if upload_file is not None:
#     st.write('업로드된 파일:', upload_file.name) 
# else:
#     st.write('')



# agree = st.checkbox("동의합니다")
# if agree:
#     st.write("동의하셨습니다!")


# selected_option = st.radio("옵션을 선택하세요", ("옵션 1", "옵션 2", "옵션 3"))
# st.write(f"선택된 옵션: {selected_option}")

# fruit = st.selectbox("과일을 선택하세요", ["사과", "바나나", "오렌지"])
# st.write(f"선택한 과일: {fruit}")


# planets = st.multiselect("행성을 선택하세요", ["목성", "화성", "해왕성"])
# st.write(f"선택한 행성: {planets}")


# rating = st.select_slider("평가를 선택하세요", ["나쁨", "보통", "좋음", "최고"])
# st.write(f"선택한 평가: {rating}")

# st.video("./images/scuba.mp4")
# st.divider()


# st.json({"이름": "고희동", "나이": 27, "거주지": "쌍문동"})
# st.write(" ")
# st.divider()

# st.metric(label="LG전자", value="78,000원", delta="2.12%")
# st.metric(label="현대차", value="150,000원", delta="-1.25%")
# st.write(" ")
# st.divider()

# df = pd.DataFrame(
#     np.random.randn(500, 2) / [50, 50]
#     + [
#         37.76,
#         -122.4,
#     ],  # 샌프란시스코 주변 랜덤 좌표   37.76, -122.4
#     columns=["lat", "lon"],
# )
# st.map(df)
# st.write(" ")
# st.write(" ")

# st.button('저장처리 st.button')
# st.success("작업 완료 st.success")
# st.warning("이 작업은 주의가 필요합니다. st.warning")
# st.success("작업이 성공적으로 완료되었습니다! st.success")
# # st.balloons()  # 축하 애니메이션
# st.divider()


# tab1, tab2, tab3 = st.tabs(['rest', 'flower','iris'])
# with tab1:
#     st.header("힐링휴식")
#     image = Image.open("./images/a1.png")
#     image = image.resize((500, 250))
#     st.image(image)


# with tab2:
#     st.header("튤립")
#     image = Image.open("./images/tulips.png")
#     image = image.resize((500, 250))
#     st.image(image)

# with tab3:
#     st.header("iris")
#     image = Image.open("./images/hydran.png")
#     image = image.resize((500, 250))
#     st.image(image)
