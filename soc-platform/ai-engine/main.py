
def score(alert):
    score = 0
    if alert.get("severity") == "high":
        score += 50
    if "failed login" in alert.get("message","").lower():
        score += 30
    return {"fp_score": score, "auto_close": score < 40}

print("AI engine ready")
