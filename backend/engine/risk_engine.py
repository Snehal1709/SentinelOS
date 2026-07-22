def calculate_risk(data):
    score = 0

    if data["gas"] >= 50:
        score += 40

    if data["temperature"] >= 45:
        score += 20

    if data["pressure"] >= 70:
        score += 20

    if data["workers"] >= 8:
        score += 10

    if data["hot_work"]:
        score += 10

    if score >= 80:
        level = "CRITICAL"
    elif score >= 60:
        level = "HIGH"
    elif score >= 30:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "score": score,
        "level": level
    }