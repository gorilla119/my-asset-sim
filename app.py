import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ページの設定
st.set_page_config(page_title="マイ資産シミュレーター", layout="wide")

st.title("📈 将来資産推移シミュレーター")
st.caption("現在の資産、月々の積立、期待利回りに基づいた将来予測")

# サイドバーに入力項目を配置
with st.sidebar:
    st.header("シミュレーション設定")
    current_asset = st.number_input("現在の資産額 (万円)", min_value=0, value=100, step=10)
    monthly_investment = st.number_input("月々の積立額 (万円)", min_value=0, value=10, step=1)
    annual_return_pct = st.slider("期待利回り (%)", min_value=0.0, max_value=15.0, value=5.0, step=0.1)
    years = st.slider("シミュレーション期間 (年)", min_value=1, max_value=50, value=20)

# 計算ロジック
annual_return = annual_return_pct / 100
months = years * 12
data = []
current = current_asset

for m in range(1, months + 1):
    # 月複利で計算
    current = current * (1 + annual_return / 12) + monthly_investment
    if m % 12 == 0:
        year = m // 12
        data.append({"年後": year, "資産残高 (万円)": int(current)})

df = pd.DataFrame(data)

# メイン画面のレイアウト
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader(f"{years}年後の資産推移")
    # グラフの表示
    st.line_chart(df.set_index("年後"))

with col2:
    st.subheader("シミュレーション結果")
    final_amount = df.iloc[-1]["資産残高 (万円)"]
    st.metric("最終資産額", f"{final_amount:,} 万円")
    
    st.write(f"現在の {current_asset} 万円を、年利 {annual_return_pct}% で運用しながら")
    st.write(f"毎月 {monthly_investment} 万円ずつ積み立てると、")
    st.write(f"**{years}年後には約 {final_amount/10000:.2f} 億円** になります。")

# データテーブルの表示
if st.checkbox("詳細データを表示"):
    st.table(df)

st.info("※このシミュレーションは複利計算に基づいた概算であり、将来の運用成果を保証するものではありません。")import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ページの設定
st.set_page_config(page_title="マイ資産シミュレーター", layout="wide")

st.title("📈 将来資産推移シミュレーター")
st.caption("現在の資産、月々の積立、期待利回りに基づいた将来予測")

# サイドバーに入力項目を配置
with st.sidebar:
    st.header("シミュレーション設定")
    current_asset = st.number_input("現在の資産額 (万円)", min_value=0, value=100, step=10)
    monthly_investment = st.number_input("月々の積立額 (万円)", min_value=0, value=10, step=1)
    annual_return_pct = st.slider("期待利回り (%)", min_value=0.0, max_value=15.0, value=5.0, step=0.1)
    years = st.slider("シミュレーション期間 (年)", min_value=1, max_value=50, value=20)

# 計算ロジック
annual_return = annual_return_pct / 100
months = years * 12
data = []
current = current_asset

for m in range(1, months + 1):
    # 月複利で計算
    current = current * (1 + annual_return / 12) + monthly_investment
    if m % 12 == 0:
        year = m // 12
        data.append({"年後": year, "資産残高 (万円)": int(current)})

df = pd.DataFrame(data)

# メイン画面のレイアウト
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader(f"{years}年後の資産推移")
    # グラフの表示
    st.line_chart(df.set_index("年後"))

with col2:
    st.subheader("シミュレーション結果")
    final_amount = df.iloc[-1]["資産残高 (万円)"]
    st.metric("最終資産額", f"{final_amount:,} 万円")
    
    st.write(f"現在の {current_asset} 万円を、年利 {annual_return_pct}% で運用しながら")
    st.write(f"毎月 {monthly_investment} 万円ずつ積み立てると、")
    st.write(f"**{years}年後には約 {final_amount/10000:.2f} 億円** になります。")

# データテーブルの表示
if st.checkbox("詳細データを表示"):
    st.table(df)

st.info("※このシミュレーションは複利計算に基づいた概算であり、将来の運用成果を保証するものではありません。")
