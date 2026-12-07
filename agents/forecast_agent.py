def run_forecast(df):
    hours = [int(row["hour"]) for row in df]
    base = [float(row["base_load_kw"]) for row in df]
    ev_demand = [float(row["ev_demand_kw"]) for row in df]
    total = [b + e for b, e in zip(base, ev_demand)]
    peak_idx = max(range(len(total)), key=lambda i: total[i])
    return {
        "hours": hours,
        "hourly_base_kw": base,
        "hourly_ev_demand_kw": ev_demand,
        "hourly_total_kw": total,
        "peak_kw": max(total),
        "peak_hour": hours[peak_idx],
        "average_kw": sum(total)/len(total),
        "method": "입력 CSV의 시간대별 기본부하 + EV 수요 합산 통계"
    }
