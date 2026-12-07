def run_ev_planning(df, ev_count, ev_energy_kwh, available_capacity_kw):
    hours = [int(row["hour"]) for row in df]
    total_energy = max(0, ev_count * ev_energy_kwh)
    # 가상 운영 가정: 8개 시간 슬롯에 나누어 충전, 기본부하가 낮고 잔여용량이 큰 시간 우선
    candidates = sorted(range(len(hours)), key=lambda i: (float(df[i]["base_load_kw"]), -available_capacity_kw[i]))
    remaining = total_energy
    allocation = [0.0] * len(hours)
    for i in candidates:
        if remaining <= 0:
            break
        max_slot_energy = max(0.0, available_capacity_kw[i] * 1.0)  # 1시간 슬롯 가정
        assigned = min(remaining, max_slot_energy)
        allocation[i] = assigned
        remaining -= assigned
    return {
        "vehicle_count": ev_count,
        "energy_per_vehicle_kwh": ev_energy_kwh,
        "total_energy_kwh": total_energy,
        "hourly_charge_kw": [round(x,1) for x in allocation],
        "unallocated_energy_kwh": round(remaining,1),
        "assumption": "시간 슬롯 1시간, 차량별 충전량 동일, 기본부하가 낮은 시간대 우선 배분"
    }
