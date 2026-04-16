import tkinter as tk
import threading
import platform

try:
    import winsound
except ImportError:
    winsound = None

try:
    import pyttsx3
except ImportError:
    pyttsx3 = None


_last_alert_state = {
    "risk_level": "SAFE"
}


def _speak_text(text):
    if pyttsx3 is None:
        return
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 165)
        engine.setProperty("volume", 1.0)
        engine.say(text)
        engine.runAndWait()
    except Exception:
        pass


def _play_windows_sound(risk_level):
    if winsound is None:
        return

    try:
        if risk_level == "SCAM":
            for _ in range(2):
                winsound.Beep(1400, 300)
                winsound.Beep(1000, 220)
                winsound.Beep(1600, 350)
        elif risk_level == "SUSPICIOUS":
            winsound.Beep(900, 220)
            winsound.Beep(1100, 180)
    except Exception:
        pass


def play_alert_sound(risk_level):
    if platform.system().lower() == "windows":
        threading.Thread(
            target=_play_windows_sound,
            args=(risk_level,),
            daemon=True
        ).start()


def speak_alert_message(risk_level):
    if risk_level == "SCAM":
        text = "Warning. This call may be a scam. Please disconnect immediately,This call may be a scam. Please disconnect immediately"
    elif risk_level == "SUSPICIOUS":
        text = "Caution. Suspicious call detected. Please verify the caller."
    else:
        return

    threading.Thread(
        target=_speak_text,
        args=(text,),
        daemon=True
    ).start()


def should_trigger_alert(new_risk_level):
    old_risk_level = _last_alert_state["risk_level"]

    if new_risk_level in ["SCAM", "SUSPICIOUS"] and old_risk_level != new_risk_level:
        _last_alert_state["risk_level"] = new_risk_level
        return True

    if new_risk_level == "SAFE":
        _last_alert_state["risk_level"] = "SAFE"

    return False


def reset_alert_state():
    _last_alert_state["risk_level"] = "SAFE"


def show_alert(root, risk_level, risk_score):
    if not should_trigger_alert(risk_level):
        return

    alert = tk.Toplevel(root)
    alert.overrideredirect(True)
    alert.attributes("-topmost", True)
    alert.configure(bg="#07111F")

    width = 520
    height = 255

    screen_w = alert.winfo_screenwidth()
    x = screen_w - width - 25
    y = 35

    alert.geometry(f"{width}x{height}+{x}+{y}")

    if risk_level == "SCAM":
        main_color = "#FF4D6D"
        title_text = "HIGH RISK SCAM ALERT"
        subtitle = "Critical fraud pattern detected in live conversation"
        action = "Action: Warn user immediately and recommend call termination"
        icon = "!"
    elif risk_level == "SUSPICIOUS":
        main_color = "#F5B700"
        title_text = "SUSPICIOUS CALL DETECTED"
        subtitle = "Potential scam indicators found in transcript"
        action = "Action: Ask user to verify caller identity before continuing"
        icon = "!"
    else:
        return

    outer = tk.Frame(alert, bg=main_color)
    outer.pack(fill="both", expand=True, padx=2, pady=2)

    card = tk.Frame(outer, bg="#0D1B2A")
    card.pack(fill="both", expand=True, padx=2, pady=2)

    header = tk.Frame(card, bg="#0D1B2A")
    header.pack(fill="x", padx=18, pady=(16, 8))

    tk.Label(
        header,
        text=icon,
        font=("Arial", 26, "bold"),
        bg="#0D1B2A",
        fg=main_color
    ).pack(side="left")

    tk.Label(
        header,
        text=title_text,
        font=("Arial", 18, "bold"),
        bg="#0D1B2A",
        fg=main_color
    ).pack(side="left", padx=(12, 0))

    tk.Label(
        card,
        text=subtitle,
        font=("Arial", 12),
        bg="#0D1B2A",
        fg="#DDEBFF",
        wraplength=450,
        justify="left"
    ).pack(anchor="w", padx=20, pady=(4, 8))

    tk.Label(
        card,
        text=f"Risk Score: {risk_score}/100",
        font=("Arial", 28, "bold"),
        bg="#0D1B2A",
        fg="white"
    ).pack(anchor="w", padx=20, pady=(4, 8))

    tk.Label(
        card,
        text=action,
        font=("Arial", 11),
        bg="#0D1B2A",
        fg="#8FA9C4",
        wraplength=450,
        justify="left"
    ).pack(anchor="w", padx=20, pady=(0, 12))

    footer = tk.Frame(card, bg="#0D1B2A")
    footer.pack(fill="x", padx=20, pady=(0, 16))

    tk.Button(
        footer,
        text="Dismiss",
        font=("Arial", 10, "bold"),
        bg="#17304A",
        fg="white",
        relief="flat",
        bd=0,
        padx=16,
        pady=8,
        command=alert.destroy,
        cursor="hand2"
    ).pack(side="left")

    status_bar = tk.Frame(card, bg=main_color, height=4)
    status_bar.pack(side="bottom", fill="x")

    final_x = x
    start_x = screen_w
    step = 40

    def slide_in(current_x):
        if not alert.winfo_exists():
            return
        if current_x <= final_x:
            alert.geometry(f"{width}x{height}+{final_x}+{y}")
            return
        alert.geometry(f"{width}x{height}+{current_x}+{y}")
        alert.after(10, lambda: slide_in(current_x - step))

    def auto_close():
        if alert.winfo_exists():
            alert.destroy()

    slide_in(start_x)
    play_alert_sound(risk_level)
    speak_alert_message(risk_level)
    alert.after(5000, auto_close)