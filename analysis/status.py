from config import THRESHOLDS

def status(score: float) -> str:
    t = THRESHOLDS
    if score < t["gridlock"]:  return "GRIDLOCK"
    if score < t["heavy"]:     return "HEAVY"
    if score < t["moderate"]:  return "MODERATE"
    return                            "CLEAR"