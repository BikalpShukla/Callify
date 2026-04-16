from nlp.inference import predict_transcript


def classify_transcript(text: str) -> dict:
    return predict_transcript(text)