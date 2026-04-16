from detection.rules import analyze_text
from nlp.bert_inference import bert_predict


def calculate_risk_score(text: str) -> dict:
    analysis = analyze_text(text)
    nlp_result = bert_predict(text)

    scam_score = len(analysis["scam_matches"]) * 10
    urgency_score = len(analysis["urgency_matches"]) * 10
    threat_score = len(analysis["threat_matches"]) * 15

    nlp_score = 0
    if nlp_result["prediction"] == 1:
        nlp_score = int(nlp_result["confidence"] * 50)

    total_score = scam_score + urgency_score + threat_score + nlp_score
    total_score = min(total_score, 100)

    if nlp_result["prediction"] == 1 and nlp_result["confidence"] >= 0.85:
        risk_level = "SCAM"
    elif nlp_result["prediction"] == 1 and nlp_result["confidence"] >= 0.55:
        risk_level = "SUSPICIOUS"
    elif total_score >= 70:
        risk_level = "SCAM"
    elif total_score >= 35:
        risk_level = "SUSPICIOUS"
    else:
        risk_level = "SAFE"

    return {
        "risk_level": risk_level,
        "risk_score": total_score,
        "analysis": analysis,
        "nlp_result": nlp_result
    }