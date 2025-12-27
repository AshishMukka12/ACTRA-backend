def calculate_risk(attrs):
    risk = 0
    if attrs.get("new_location"):
        risk += 30
    if attrs.get("failed_attempts", 0) > 2:
        risk += 40
    if attrs.get("unknown_device"):
        risk += 20
    return risk

def risk_decision(score):
    if score < 40:
        return "ALLOW"
    elif score < 70:
        return "VERIFY"
    else:
        return "BLOCK"
