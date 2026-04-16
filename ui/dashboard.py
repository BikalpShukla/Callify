import tkinter as tk
from alerts.notifier import show_alert


def format_matches(label: str, matches: list[str]) -> str:
    if matches:
        return f"{label}: " + ", ".join(matches)
    return f"{label}: None"


def launch_dashboard(
    transcript_text="",
    risk_level="SAFE",
    risk_score=0,
    analysis=None,
    nlp_result=None
):
    if analysis is None:
        analysis = {
            "scam_matches": [],
            "urgency_matches": [],
            "threat_matches": []
        }

    if nlp_result is None:
        nlp_result = {
            "label": "SAFE",
            "confidence": 0.0
        }

    root = tk.Tk()
    root.title("Callify")
    root.geometry("850x700")
    root.configure(bg="white")

    colors = {
        "SAFE": "green",
        "SUSPICIOUS": "orange",
        "SCAM": "red"
    }

    status_color = colors.get(risk_level, "black")

    title = tk.Label(
        root,
        text="Callify - Real-Time Scam Call Detector",
        font=("Arial", 22, "bold"),
        bg="white",
        fg="black"
    )
    title.pack(pady=20)

    status_label = tk.Label(
        root,
        text=f"Status: {risk_level}",
        font=("Arial", 18, "bold"),
        bg="white",
        fg=status_color
    )
    status_label.pack(pady=10)

    score_label = tk.Label(
        root,
        text=f"Risk Score: {risk_score}/100",
        font=("Arial", 16),
        bg="white",
        fg=status_color
    )
    score_label.pack(pady=5)

    alert_text = "No active alert"
    if risk_level == "SCAM":
        alert_text = "Immediate warning issued to user"
    elif risk_level == "SUSPICIOUS":
        alert_text = "Caution: suspicious call detected"

    alert_label = tk.Label(
        root,
        text=alert_text,
        font=("Arial", 14, "bold"),
        bg="white",
        fg="purple"
    )
    alert_label.pack(pady=8)

    nlp_label = tk.Label(
        root,
        text=f"NLP Prediction: {nlp_result['label']} (Confidence: {nlp_result['confidence']:.2f})",
        font=("Arial", 13, "bold"),
        bg="white",
        fg="darkblue"
    )
    nlp_label.pack(pady=8)

    transcript_title = tk.Label(
        root,
        text="Transcript:",
        font=("Arial", 14, "bold"),
        bg="white",
        fg="black"
    )
    transcript_title.pack(pady=(20, 5))

    transcript_label = tk.Label(
        root,
        text=transcript_text if transcript_text else "No transcript available",
        font=("Arial", 13),
        bg="white",
        fg="gray",
        wraplength=760,
        justify="center"
    )
    transcript_label.pack(pady=10)

    analysis_title = tk.Label(
        root,
        text="Detection Analysis:",
        font=("Arial", 14, "bold"),
        bg="white",
        fg="black"
    )
    analysis_title.pack(pady=(20, 10))

    scam_label = tk.Label(
        root,
        text=format_matches("Scam Keywords", analysis["scam_matches"]),
        font=("Arial", 12),
        bg="white",
        fg="black",
        wraplength=760,
        justify="left"
    )
    scam_label.pack(pady=4)

    urgency_label = tk.Label(
        root,
        text=format_matches("Urgency Keywords", analysis["urgency_matches"]),
        font=("Arial", 12),
        bg="white",
        fg="black",
        wraplength=760,
        justify="left"
    )
    urgency_label.pack(pady=4)

    threat_label = tk.Label(
        root,
        text=format_matches("Threat Keywords", analysis["threat_matches"]),
        font=("Arial", 12),
        bg="white",
        fg="black",
        wraplength=760,
        justify="left"
    )
    threat_label.pack(pady=4)

    if risk_level in ["SCAM", "SUSPICIOUS"]:
        root.after(300, lambda: show_alert(risk_level, risk_score))

    root.mainloop()