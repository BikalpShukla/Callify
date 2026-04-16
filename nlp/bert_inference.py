import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_DIR = "models/nlp/bert_model"

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_DIR)
model.to(device)
model.eval()


def bert_predict(text: str) -> dict:
    if not text or not text.strip():
        return {
            "prediction": 0,
            "label": "SAFE",
            "confidence": 0.0
        }

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=128
    )

    inputs = {key: val.to(device) for key, val in inputs.items()}

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=1)[0]

    pred = int(torch.argmax(probs).item())
    confidence = float(torch.max(probs).item())
    label = "SCAM" if pred == 1 else "SAFE"

    return {
        "prediction": pred,
        "label": label,
        "confidence": confidence
    }