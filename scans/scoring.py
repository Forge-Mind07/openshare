def decide_action(score: int):
    if score >= 80:
        return "REMOVE_IMMEDIATELY"
    elif score >= 40:
        return "REVIEW"
    return "SAFE"
