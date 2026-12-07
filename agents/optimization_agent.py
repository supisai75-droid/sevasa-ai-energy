def run_optimization(forecast, peak_limit_kw):
    total = forecast["hourly_total_kw"]
    hours = forecast["hours"]
    recommended = []
    exceed = []
    for h, load in zip(hours, total):
        if load > peak_limit_kw:
            exceed.append({"hour": h, "load_kw": round(load, 1), "over_limit_kw": round(load-peak_limit_kw, 1)})
        recommended.append(round(min(load, peak_limit_kw), 1))
    available = [max(0.0, peak_limit_kw - x) for x in forecast["hourly_base_kw"]]
    return {
        "peak_limit_kw": peak_limit_kw,
        "exceedance_hours": exceed,
        "recommended_total_kw": recommended,
        "available_ev_capacity_kw": [round(x,1) for x in available],
        "note": "단순 피크 상한 비교 및 잔여 용량 산출이며, 실제 설비별 제어 최적화는 아님"
    }
