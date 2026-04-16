# from nlp.model_loader import load_model

# model, vectorizer = load_model()


# def predict_transcript(text: str) -> dict:
#     if not text or not text.strip():
#         return {
#             "prediction": 0,
#             "label": "SAFE",
#             "confidence": 0.0
#         }

#     X = vectorizer.transform([text])
#     pred = model.predict(X)[0]

#     confidence = 0.0
#     if hasattr(model, "predict_proba"):
#         probs = model.predict_proba(X)[0]
#         confidence = float(max(probs))
#     else:
#         confidence = 1.0

#     label = "SCAM" if pred == 1 else "SAFE"

#     return {
#         "prediction": int(pred),
#         "label": label,
#         "confidence": confidence
#     }