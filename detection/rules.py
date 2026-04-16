SCAM_KEYWORDS = [
    "otp",
    "bank",
    "account",
    "blocked",
    "block",
    "payment",
    "transfer",
    "verify",
    "verification",
    "details",
    "card",
    "pin"
]

URGENCY_KEYWORDS = [
    "urgent",
    "immediately",
    "now",
    "today",
    "quickly",
    "asap"
]

THREAT_KEYWORDS = [
    "blocked",
    "block",
    "suspended",
    "legal",
    "penalty",
    "arrest",
    "deactivate"
]


def find_matching_keywords(text: str, keywords: list[str]) -> list[str]:
    text = text.lower()
    return [word for word in keywords if word in text]


def analyze_text(text: str) -> dict:
    scam_matches = find_matching_keywords(text, SCAM_KEYWORDS)
    urgency_matches = find_matching_keywords(text, URGENCY_KEYWORDS)
    threat_matches = find_matching_keywords(text, THREAT_KEYWORDS)

    return {
        "scam_matches": scam_matches,
        "urgency_matches": urgency_matches,
        "threat_matches": threat_matches,
    }