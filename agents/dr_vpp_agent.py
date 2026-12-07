def run_dr_analysis(forecast, optimization, reward_price):
    excess = sum(x["over_limit_kw"] for x in optimization["exceedance_hours"])
    # 감축량은 초과분 합계 이내의 참고 시나리오이며 실제 DR 자원량이 아님
    assumed_reduction_kwh = round(excess, 1)
    reward = round(assumed_reduction_kwh * reward_price)
    return {
        "assumed_reduction_kwh": assumed_reduction_kwh,
        "reward_price_krw_per_kwh": reward_price,
        "estimated_reward_krw": reward,
        "basis": "피크 기준 초과분의 시간별 합계를 단순 감축량으로 가정한 시나리오",
        "caution": "실제 DR 참여자원·계약·계통지시·정산단가를 반영하지 않은 참고 계산"
    }
