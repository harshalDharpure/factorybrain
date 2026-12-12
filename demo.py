def run(choice):
    samples = {"normal": [70, 71, 69, 72, 70], "fault": [70, 71, 69, 72, 92]}
    if choice not in samples: raise ValueError("Unknown scenario")
    values = samples[choice]; baseline = sum(values[:4])/4; deviation = values[-1]-baseline
    return {"synthetic_temperature_c": values, "baseline_c": baseline, "latest_deviation_c": deviation, "alert": deviation > 10, "action": "Human review; no equipment control"}
