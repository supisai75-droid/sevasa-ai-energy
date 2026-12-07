from agents.forecast_agent import run_forecast
from agents.optimization_agent import run_optimization
from agents.ev_agent import run_ev_planning
from agents.dr_vpp_agent import run_dr_analysis
from agents.report_agent import build_report

def run_energy_workflow(df, peak_limit_kw, ev_count, ev_energy_kwh, dr_reward_krw_per_kwh):
    logs = []
    def log(agent, output, summary):
        logs.append({"agent": agent, "status": "완료", "summary": summary, "output": output})

    request = {
        "goal": "다음 운영일 전력 피크 위험을 검토하고 EV 충전 운영안을 제안",
        "peak_limit_kw": peak_limit_kw,
        "ev_count": ev_count,
        "ev_energy_kwh": ev_energy_kwh
    }
    log("CEO Agent", request, "사용자 요청을 구조화하고 5개 전문 에이전트의 실행 순서를 결정했습니다.")

    forecast = run_forecast(df)
    log("Forecast Agent", forecast, "시간대별 기본 부하와 최대 부하를 계산했습니다. 본 프로토타입은 샘플 데이터 기반 통계 예측을 사용합니다.")

    optimization = run_optimization(forecast, peak_limit_kw)
    log("Optimization Agent", optimization, "피크 기준을 확인하고 초과 가능 시간대에 대한 운영 권고를 생성했습니다.")

    ev = run_ev_planning(df, ev_count, ev_energy_kwh, optimization["available_ev_capacity_kw"])
    log("EV Charging Agent", ev, "충전 총량을 산출하고 시간대별 권고 충전 전력을 배분했습니다.")

    # EV 충전 권고량을 기본 부하에 더해 최종 시간대별 운영 시나리오를 구성
    optimization["recommended_total_kw"] = [
        round(float(base) + float(charge), 1)
        for base, charge in zip(forecast["hourly_base_kw"], ev["hourly_charge_kw"])
    ]

    dr = run_dr_analysis(forecast, optimization, dr_reward_krw_per_kwh)
    log("DR/VPP Agent", dr, "피크 초과 위험 완화에 활용할 수 있는 가정상 감축량과 보상액을 계산했습니다.")

    recommendations = []
    if forecast["peak_kw"] > peak_limit_kw:
        recommendations.append("예측 피크가 설정 기준을 초과하므로, 피크 시간대의 비필수 부하 조정 가능성을 운영자가 검토하세요.")
    else:
        recommendations.append("샘플 데이터 기준 예측 피크는 설정 기준 이내입니다. 실제 계량 데이터로 재검증하세요.")
    recommendations.append("EV 충전은 상대적으로 부하가 낮은 시간대로 분산하고, 차량 출차 시각·최소 충전량을 실제 운영조건에 반영하세요.")
    recommendations.append("DR/VPP 보상액은 단순 가정 단가를 적용한 참고치이며, 실제 참여 가능량·정산 규칙·계약조건 확인이 필요합니다.")
    recommendations.append("어떠한 제어 명령도 자동 실행하지 않으며, 현장 운영자 검토 및 승인 후 별도 시스템에서 수행해야 합니다.")

    result = {
        "request": request, "forecast": forecast, "optimization": optimization,
        "ev": ev, "dr": dr, "agent_log": logs, "recommendations": recommendations
    }
    result["markdown_report"] = build_report(result)
    logs.append({"agent": "Report Agent", "status": "완료", "summary": "전체 분석 결과와 주요 가정·한계를 Markdown 보고서로 정리했습니다.", "output": {"file": "sevasa_energy_report.md", "sections": ["총괄 요약", "에이전트별 결과", "운영 권고", "주요 가정 및 한계"]}})
    return result
