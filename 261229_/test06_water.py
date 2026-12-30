import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
from datetime import timedelta

st.header("상수관로 유량,압력, 데이터 미리보기")
st.sidebar.header("필터")


# 1) csv파일 --------------------------------------------------------------
df = pd.read_csv("data/water_pipe_sample_data.csv") 
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce", utc=True) # 문자를 시간형으로바꿈
df = df.dropna(subset=["timestamp"]).reset_index(drop=True)

# 압력 단위 처리: pressure_unit 없으면 값 범위로 추정(kPa면 bar로 변환)
if "pressure_unit" in df.columns:
    is_kpa = df["pressure_unit"].astype(str).str.lower().eq("kpa")
    df["pressure_bar"] = np.where(is_kpa, df["pressure"]/100.0, df["pressure"])
else:
    med = df["pressure"].dropna().median() #중앙값
    looks_kpa = med is not np.nan and med >= 10  # 대략적 기준: 10 이상이면 kPa로 간주
    df["pressure_bar"] = df["pressure"]/100.0 if looks_kpa else df["pressure"]

# 2) 사용자 입력 --------------------------------------------------------------
days = st.sidebar.selectbox("기간(일)", [1,3,7,14,30], index=2)
zone_opt = ["전체"] + sorted(df["zone"].dropna().unique().tolist())
zone = st.sidebar.selectbox("구간(zone)", zone_opt, index=0)

# 3) 기간 계산 ---------------------------------------------------------------
end_date = df["timestamp"].dt.tz_convert("Asia/Seoul").max().date()
start_date = end_date - timedelta(days=days-1)

prev_start = start_date - timedelta(days=days)
prev_end   = start_date - timedelta(days=1)

# 4) 필터링 -------------------------------------------------------------------
mask_cur  = df["timestamp"].dt.date.between(start_date, end_date)
mask_prev = df["timestamp"].dt.date.between(prev_start, prev_end)

if zone == "전체":
    mask_zone = pd.Series(True, index=df.index)
else:
    mask_zone = (df["zone"] == zone)

cur  = df[mask_cur & mask_zone]
prev = df[mask_prev & mask_zone]

# 5) 유틸 ---------------------------------------------------------------------
def mean_or_nan(s: pd.Series):
    s = s.dropna()
    return float(s.mean()) if not s.empty else np.nan

def pct(cur_v, prev_v):
    if pd.isna(cur_v) or pd.isna(prev_v) or prev_v == 0: return None
    return (cur_v - prev_v) / prev_v * 100

# 6) KPI 계산 -----------------------------------------------------------------
# KPI(Key Performance Indicator, 핵심성과지표)는 목표가 어느 정도 달성되었는지 숫자로 측정하는 지표이다.
# 무엇을 측정할 것인가?
# 목표값과 실제 실적은 얼마인가?
# 값이 높을수록 좋은 지표인지, 낮을수록 좋은 지표인지 구분한다.

avg_flow_c,  avg_flow_p  = mean_or_nan(cur["flow_rate"]),  mean_or_nan(prev["flow_rate"])
avg_press_c, avg_press_p = mean_or_nan(cur["pressure_bar"]), mean_or_nan(prev["pressure_bar"])

# 7) KPI 카드 + 라벨 보강 -----------------------------------------------------
zlabel = "" if zone == "전체" else f" · {zone}"
col1, col2 = st.columns(2)

with col1:
    d = pct(avg_flow_c, avg_flow_p)
    st.metric(f"평균 유량(L/s) · 최근 {days}일{zlabel}",
              value="N/A" if pd.isna(avg_flow_c) else f"{avg_flow_c:.2f}",
              delta=None if d is None else f"{d:+.1f}%")
    st.caption(f"비교 대상: 직전 {days}일 ({prev_start} ~ {prev_end})")

with col2:
    d = pct(avg_press_c, avg_press_p)
    st.metric(f"평균 압력(bar) · 최근 {days}일{zlabel}",
              value="N/A" if pd.isna(avg_press_c) else f"{avg_press_c:.2f}",
              delta=None if d is None else f"{d:+.1f}%")
    st.caption(f"비교 대상: 직전 {days}일 ({prev_start} ~ {prev_end})")

# 8) 추세 차트 -----------------------------------------------------------
st.subheader("최근 기간 유량 추세" + zlabel)
if not cur.empty:
    ch = alt.Chart(cur).mark_line().encode(
        x=alt.X("timestamp:T", title="시간"),
        y=alt.Y("flow_rate:Q", title="유량(L/s)"),
        tooltip=["timestamp:T","zone:N","flow_rate:Q","pressure_bar:Q"]
    ).properties(height=220)
    st.altair_chart(ch, use_container_width=True)
else:
    st.info("선택한 기간/구간에 데이터가 없습니다.")

# 9) 데이터 미리보기 ---------------------------------------------------
with st.expander("데이터 미리보기"):
    st.write("현재 기간(cur) 샘플:", cur.head())
    st.write("직전 기간(prev) 샘플:", prev.head())


