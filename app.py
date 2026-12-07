import streamlit as st
import csv
from pathlib import Path
from datetime import datetime
from agents.orchestrator import run_energy_workflow

st.set_page_config(page_title="SEVASA AI ENERGY", page_icon="⚡", layout="wide")
st.title("⚡ SEVASA AI ENERGY MANAGER")
st.caption("AI 기반 전력·충전 통합 자율운영 멀티에이전트 프로토타입")
st.info("과제용 시뮬레이션입니다. 실제 설비 제어·전력시장 정산·실시간 계량기 연동은 수행하지 않습니다.")

DATA = Path(__file__).parent / "data" / "sample_power_data.csv"
with DATA.open(encoding="utf-8-sig", newline="") as f:
    df = [{k: (float(v) if k != "hour" else int(v)) for k, v in row.items()} for row in csv.DictReader(f)]

with st.sidebar:
    st.header("운영 조건")
    peak_limit = st.number_input("피크 기준 전력 (kW)", min_value=100, max_value=10000, value=1500, step=50)
    ev_count = st.number_input("충전 대상 차량 수", min_value=0, max_value=300, value=24, step=1)
    ev_energy = st.number_input("차량당 필요 충전량 (kWh)", min_value=0.0, max_value=100.0, value=12.0, step=1.0)
    dr_price = st.number_input("DR 가정 보상단가 (원/kWh)", min_value=0, max_value=10000, value=300, step=50)
    run = st.button("AI 에이전트 분석 실행", type="primary", use_container_width=True)

st.subheader("1. 입력 데이터")
st.write("샘플 데이터는 가상 건물의 시간대별 기본부하와 EV 충전 수요를 나타냅니다. CSV를 교체해 자체 데이터를 시험할 수 있습니다.")
st.markdown("| 시간 | 기본 부하(kW) | EV 수요(kW) |\n|---:|---:|---:|\n" + "\n".join(
    f"| {int(row['hour'])}시 | {row['base_load_kw']:.1f} | {row['ev_demand_kw']:.1f} |" for row in df
))

if run:
    with st.spinner("CEO Agent가 전문 에이전트에게 분석을 배정하고 있습니다..."):
        result = run_energy_workflow(
            df=df,
            peak_limit_kw=float(peak_limit),
            ev_count=int(ev_count),
            ev_energy_kwh=float(ev_energy),
            dr_reward_krw_per_kwh=float(dr_price)
        )
    st.session_state["result"] = result

if "result" in st.session_state:
    r = st.session_state["result"]
    st.divider()
    st.subheader("2. 분석 결과")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("예측 최대 부하", f'{r["forecast"]["peak_kw"]:.0f} kW')
    c2.metric("피크 기준 초과", "예상" if r["forecast"]["peak_kw"] > peak_limit else "아님")
    c3.metric("EV 총 충전 수요", f'{r["ev"]["total_energy_kwh"]:.0f} kWh')
    c4.metric("DR 가정 보상액", f'{r["dr"]["estimated_reward_krw"]:,.0f} 원')
    st.subheader("3. 시간대별 운영 권고")
    st.markdown("| 시간 | 기본 부하(kW) | EV 권고 충전(kW) | 권고 후 합산(kW) |\n|---:|---:|---:|---:|\n" + "\n".join(
        f"| {hour}시 | {base:.1f} | {charge:.1f} | {total:.1f} |"
        for hour, base, charge, total in zip(
            r["forecast"]["hours"], r["forecast"]["hourly_base_kw"],
            r["ev"]["hourly_charge_kw"], r["optimization"]["recommended_total_kw"]
        )
    ))
    st.subheader("4. 에이전트 실행 로그")
    for item in r["agent_log"]:
        with st.expander(item["agent"] + " — " + item["status"], expanded=False):
            st.write(item["summary"])
            st.json(item["output"])
    st.subheader("5. 종합 권고")
    for item in r["recommendations"]:
        st.markdown(f"- {item}")
    report = r["markdown_report"]
    st.download_button("Markdown 결과보고서 다운로드", data=report, file_name="sevasa_energy_report.md", mime="text/markdown")
else:
    st.warning("왼쪽 조건을 확인하고 ‘AI 에이전트 분석 실행’을 눌러주세요.")
