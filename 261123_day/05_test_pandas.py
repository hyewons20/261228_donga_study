import streamlit as st
import pandas as pd
import altair as alt
from PIL import Image

simport streamlit as st
import pandas as pd
import altair as alt
from PIL import Image

st.title("상수관로 데이터 시각화")
# CSV 데이터 로드
df = pd.read_csv("./data/water_pipe_sample_data.csv")
st.dataframe(df.head(15))

# 차트 시각화
chart = alt.Chart(df).mark_line().encode(
    x='timestamp:T',
    y='flow_rate:Q',
    color='zone:N'
)
st.altair_chart(chart, use_container_width=True)
st.write('')
st.divider()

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
    df = pd.read_csv("./data/iris.csv")
    # st.dataframe(df.head(10))
    st.dataframe(df.tail(10))

