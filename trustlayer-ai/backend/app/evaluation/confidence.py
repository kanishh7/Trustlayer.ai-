from app.config import CONFIG

def compute_confidence(hallucination, grounding, stability):

    confidence = (
        CONFIG.hallucination_weight * (1 - hallucination)
        + CONFIG.grounding_weight * grounding
        + CONFIG.stability_weight * stability
    )

    return confidence


def risk_level(confidence):

    risk = 1 - confidence

    if risk >= CONFIG.risk_high:
        return "HIGH"

    elif risk >= CONFIG.risk_medium:
        return "MEDIUM"

    else:
        return "LOW"