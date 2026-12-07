from datetime import datetime

def build_report(r):
    f, o, e, d = r["forecast"], r["optimization"], r["ev"], r["dr"]
    lines = [
        "# SEVASA AI ENERGY 운영 분석 보고서",
        "",
        f"- 생성 시각: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "- 분석 유형: 과제용 샘플 데이터 기반 멀티에이전트 시뮬레이션",
        "",
        "## 1. 총괄 요약",
        f"- 예측 최대 부하: **{f['peak_kw']:.1f} kW** (시간대: {f['peak_hour']}시)",
        f"- 설정 피크 기준: **{o['peak_limit_kw']:.1f} kW**",
        f"- EV 충전 수요: **{e['total_energy_kwh']:.1f} kWh**",
        f"- DR 가정 보상액: **{d['estimated_reward_krw']:,.0f}원**",
        "",
        "## 2. 에이전트별 결과",
        f"- Forecast Agent: {f['method']}",
        f"- Optimization Agent: 초과 시간대 {len(o['exceedance_hours'])}개",
        f"- EV Charging Agent: 미배분 충전량 {e['unallocated_energy_kwh']:.1f} kWh",
        f"- DR/VPP Agent: 가정 감축량 {d['assumed_reduction_kwh']:.1f} kWh",
        "",
        "## 3. 운영 권고"
    ]
    lines += [f"- {x}" for x in r["recommendations"]]
    lines += [
        "",
        "## 4. 주요 가정 및 한계",
        "- 입력 데이터는 예시용 가상 데이터이며 실제 세바사 운영 데이터가 아닙니다.",
        "- 전력 예측은 입력된 시간대별 값의 합산 통계로 수행되며, 학습된 예측모델이나 실시간 예측이 아닙니다.",
        "- EV 충전 배분은 1시간 슬롯 및 단순 우선순위 가정을 사용합니다.",
        "- DR/VPP 보상액은 가정 단가를 적용한 참고치이며 실제 수익을 의미하지 않습니다.",
        "- 본 프로그램은 실제 BAS, IPCS, 충전기, KPX 또는 한전 시스템에 연결하지 않습니다.",
        "- 실제 제어는 현장 안전 검토와 운영자 승인 후 별도 시스템에서 수행해야 합니다.",
        "",
        "## 5. 데이터 출처",
        "- 사용자 제공 파일: 「세상을바꾸는사람들」 IR 발표자료(2026.01.10 파일명, 자료 내 SERIES PRE-A · OCTOBER 2026 표기)",
        "- 본 보고서의 계산값: 본 프로그램 내 샘플 CSV 및 사용자가 입력한 시뮬레이션 조건"
    ]
    return "\n".join(lines)
