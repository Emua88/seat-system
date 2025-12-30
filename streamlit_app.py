import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(layout="wide")
CSV = "seats.csv"

@st.cache_data
def load():
    return pd.read_csv(CSV)

def save(df):
    df.to_csv(CSV, index=False, encoding="utf-8-sig")
    load.clear()

st.title("📌 자리 이동 방지 시스템")

df = load()

sections = ["1분단", "2분단", "3분단"]
cols = st.columns(3)

for i, sec in enumerate(sections):
    with cols[i]:
        st.subheader(sec)
        sdf = df[df["분단"] == sec]
        for r in sdf.itertuples():
            if st.button(r.학생이름, key=str(r.Index)):
                df.loc[r.Index, "상태"] = "정상" if r.상태 == "신고" else "신고"
                df.loc[r.Index, "변경시각"] = datetime.now().strftime("%H:%M:%S")
                save(df)
                st.rerun()

st.divider()
st.subheader("🚨 신고된 학생")
st.dataframe(df[df["상태"] == "신고"])
