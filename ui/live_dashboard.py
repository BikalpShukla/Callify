import tkinter as tk
from tkinter import ttk
from alerts.notifier import show_alert, reset_alert_state


class LiveDashboard:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Callify - Live Scam Call Intelligence Dashboard")
        self.root.geometry("1400x880")
        self.root.configure(bg="#07111F")
        self.root.minsize(1250, 780)

        self.colors = {
            "SAFE": "#19C37D",
            "SUSPICIOUS": "#F5B700",
            "SCAM": "#FF4D6D"
        }

        self.bg_main = "#07111F"
        self.bg_header = "#0A1628"
        self.bg_card = "#0E1C2F"
        self.bg_card_alt = "#12243D"
        self.bg_chip = "#091523"
        self.text_primary = "#EAF3FF"
        self.text_secondary = "#90A9C7"
        self.text_muted = "#6B85A6"
        self.border = "#1A3352"
        self.accent = "#35C2FF"

        self.status_var = tk.StringVar(value="SAFE")
        self.score_var = tk.StringVar(value="0/100")
        self.alert_var = tk.StringVar(value="No active alert")
        self.transcript_var = tk.StringVar(value="Live transcript intelligence will appear here...")
        self.nlp_var = tk.StringVar(value="Prediction: N/A")
        self.scam_var = tk.StringVar(value="Scam Keywords: None")
        self.urgency_var = tk.StringVar(value="Urgency Keywords: None")
        self.threat_var = tk.StringVar(value="Threat Keywords: None")
        self.window_var = tk.StringVar(value="Window: 0")
        self.call_state_var = tk.StringVar(value="Call State: Ready")
        self.confidence_var = tk.StringVar(value="Confidence: 0.00")
        self.keyword_count_var = tk.StringVar(value="Keyword Hits: 0")
        self.recommendation_var = tk.StringVar(value="Recommendation: Continue monitoring")
        self.severity_var = tk.StringVar(value="Threat Severity: Low")
        self.citizen_var = tk.StringVar(value="Citizen Safety Mode: Active")

        self._blink_job = None
        self._scam_flash_on = False

        self._build_styles()
        self._build_ui()

    def _build_styles(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Vani.Horizontal.TProgressbar",
            troughcolor="#162741",
            bordercolor="#162741",
            background="#19C37D",
            lightcolor="#19C37D",
            darkcolor="#19C37D",
            thickness=22
        )

    def _create_card(self, parent, title):
        outer = tk.Frame(parent, bg=self.border)
        inner = tk.Frame(outer, bg=self.bg_card)
        inner.pack(fill="both", expand=True, padx=1, pady=1)

        title_label = tk.Label(
            inner,
            text=title,
            font=("Arial", 14, "bold"),
            bg=self.bg_card,
            fg=self.text_primary
        )
        title_label.pack(anchor="w", padx=18, pady=(14, 8))
        return outer, inner

    def _create_stat_card(self, parent, title, variable, accent_color):
        outer = tk.Frame(parent, bg=self.border)
        inner = tk.Frame(outer, bg=self.bg_card_alt)
        inner.pack(fill="both", expand=True, padx=1, pady=1)

        top_bar = tk.Frame(inner, bg=accent_color, height=4)
        top_bar.pack(fill="x")
        top_bar.pack_propagate(False)

        tk.Label(
            inner,
            text=title,
            font=("Arial", 10, "bold"),
            bg=self.bg_card_alt,
            fg=self.text_secondary
        ).pack(anchor="w", padx=15, pady=(12, 6))

        tk.Label(
            inner,
            textvariable=variable,
            font=("Arial", 16, "bold"),
            bg=self.bg_card_alt,
            fg=self.text_primary,
            wraplength=240,
            justify="left"
        ).pack(anchor="w", padx=15, pady=(0, 14))

        return outer

    def _create_chip(self, parent, variable, fg):
        chip = tk.Frame(parent, bg=self.bg_chip)
        tk.Label(
            chip,
            textvariable=variable,
            font=("Arial", 11),
            bg=self.bg_chip,
            fg=fg,
            wraplength=320,
            justify="left",
            anchor="w"
        ).pack(fill="x", padx=10, pady=10)
        return chip

    def _build_ui(self):
        self.main = tk.Frame(self.root, bg=self.bg_main)
        self.main.pack(fill="both", expand=True, padx=18, pady=18)

        self.header = tk.Frame(self.main, bg=self.bg_header)
        self.header.pack(fill="x", pady=(0, 14))

        header_left = tk.Frame(self.header, bg=self.bg_header)
        header_left.pack(side="left", fill="x", expand=True, padx=20, pady=16)

        self.title_label = tk.Label(
            header_left,
            text="Callify Dashboard",
            font=("Arial", 30, "bold"),
            bg=self.bg_header,
            fg=self.accent
        )
        self.title_label.pack(anchor="w")

        tk.Label(
            header_left,
            text="AI Powered Scam Call Intelligence System ",
            font=("Arial", 13),
            bg=self.bg_header,
            fg=self.text_secondary
        ).pack(anchor="w", pady=(4, 0))

        header_right = tk.Frame(self.header, bg=self.bg_header)
        header_right.pack(side="right", padx=20, pady=16)

        tk.Label(
            header_right,
            text=" Citizen Safety Mode Active ",
            font=("Arial", 11, "bold"),
            bg="#1E40AF",
            fg="white",
            padx=14,
            pady=8
        ).pack(anchor="e", pady=(0, 6))

        self.live_indicator = tk.Label(
            header_right,
            text=" LIVE THREAT MONITOR ",
            font=("Arial", 10, "bold"),
            bg="#7C3AED",
            fg="white",
            padx=14,
            pady=6
        )
        self.live_indicator.pack(anchor="e")

        body = tk.Frame(self.main, bg=self.bg_main)
        body.pack(fill="both", expand=True)

        left = tk.Frame(body, bg=self.bg_main)
        left.pack(side="left", fill="both", expand=True, padx=(0, 10))

        right = tk.Frame(body, bg=self.bg_main, width=400)
        right.pack(side="right", fill="y")
        right.pack_propagate(False)

        stats = tk.Frame(left, bg=self.bg_main)
        stats.pack(fill="x", pady=(0, 12))

        self.status_card = self._create_stat_card(stats, "SYSTEM STATUS", self.status_var, "#2563EB")
        self.status_card.pack(side="left", fill="both", expand=True, padx=(0, 6))

        self.score_card = self._create_stat_card(stats, "RISK SCORE", self.score_var, "#0EA5E9")
        self.score_card.pack(side="left", fill="both", expand=True, padx=6)

        self.alert_card = self._create_stat_card(stats, "ALERT STATE", self.alert_var, "#9333EA")
        self.alert_card.pack(side="left", fill="both", expand=True, padx=(6, 0))

        risk_outer, risk_card = self._create_card(left, "Threat Intelligence Meter")
        risk_outer.pack(fill="x", pady=(0, 12))

        self.risk_meter_label = tk.Label(
            risk_card,
            text="0%",
            font=("Arial", 30, "bold"),
            bg=self.bg_card,
            fg="#19C37D"
        )
        self.risk_meter_label.pack(anchor="w", padx=18, pady=(0, 6))

        self.progress = ttk.Progressbar(
            risk_card,
            style="Vani.Horizontal.TProgressbar",
            orient="horizontal",
            mode="determinate",
            maximum=100,
            value=0
        )
        self.progress.pack(fill="x", padx=18, pady=(0, 8))

        transcript_outer, transcript_card = self._create_card(left, "Live Call Transcript Intelligence")
        transcript_outer.pack(fill="both", expand=True, pady=(0, 12))

        self.transcript_label = tk.Label(
            transcript_card,
            textvariable=self.transcript_var,
            font=("Arial", 13),
            bg=self.bg_card,
            fg=self.text_primary,
            wraplength=830,
            justify="left",
            anchor="nw"
        )
        self.transcript_label.pack(fill="both", expand=True, padx=18, pady=(0, 16))

        history_outer, history_card = self._create_card(left, "Detection Timeline")
        history_outer.pack(fill="both", expand=True)

        self.history_box = tk.Text(
            history_card,
            height=12,
            font=("Consolas", 11),
            bg="#08121F",
            fg="#D8E8FF",
            insertbackground="white",
            relief="flat",
            wrap="word"
        )
        self.history_box.pack(fill="both", expand=True, padx=16, pady=(2, 16))
        self.history_box.config(state="disabled")

        ai_outer, ai_card = self._create_card(right, "AI Decision Engine")
        ai_outer.pack(fill="x", pady=(0, 12))

        tk.Label(
            ai_card,
            textvariable=self.nlp_var,
            font=("Arial", 12, "bold"),
            bg=self.bg_card,
            fg=self.accent,
            wraplength=330,
            justify="left"
        ).pack(anchor="w", padx=18, pady=(2, 8))

        tk.Label(
            ai_card,
            textvariable=self.confidence_var,
            font=("Arial", 11),
            bg=self.bg_card,
            fg=self.text_secondary
        ).pack(anchor="w", padx=18, pady=(0, 6))

        tk.Label(
            ai_card,
            textvariable=self.keyword_count_var,
            font=("Arial", 11),
            bg=self.bg_card,
            fg=self.text_secondary
        ).pack(anchor="w", padx=18, pady=(0, 6))

        tk.Label(
            ai_card,
            textvariable=self.severity_var,
            font=("Arial", 11, "bold"),
            bg=self.bg_card,
            fg="#F87171"
        ).pack(anchor="w", padx=18, pady=(0, 14))

        keyword_outer, keyword_card = self._create_card(right, "Keyword Intelligence")
        keyword_outer.pack(fill="x", pady=(0, 12))

        self.scam_label = self._create_chip(keyword_card, self.scam_var, "#FF7B9C")
        self.scam_label.pack(fill="x", padx=16, pady=(2, 8))

        self.urgency_label = self._create_chip(keyword_card, self.urgency_var, "#FFD166")
        self.urgency_label.pack(fill="x", padx=16, pady=8)

        self.threat_label = self._create_chip(keyword_card, self.threat_var, "#FB7185")
        self.threat_label.pack(fill="x", padx=16, pady=(8, 14))

        rec_outer, rec_card = self._create_card(right, "Recommended Action")
        rec_outer.pack(fill="x", pady=(0, 12))

        tk.Label(
            rec_card,
            textvariable=self.recommendation_var,
            font=("Arial", 12, "bold"),
            bg=self.bg_card,
            fg=self.text_primary,
            wraplength=330,
            justify="left"
        ).pack(anchor="w", padx=18, pady=(4, 10))

        ops_outer, ops_card = self._create_card(right, "Operational Insights")
        ops_outer.pack(fill="x", pady=(0, 12))

        tk.Label(
            ops_card,
            textvariable=self.window_var,
            font=("Arial", 11),
            bg=self.bg_card,
            fg=self.text_primary
        ).pack(anchor="w", padx=18, pady=(4, 8))

        tk.Label(
            ops_card,
            textvariable=self.call_state_var,
            font=("Arial", 11),
            bg=self.bg_card,
            fg=self.text_primary
        ).pack(anchor="w", padx=18, pady=(0, 8))

        tk.Label(
            ops_card,
            textvariable=self.citizen_var,
            font=("Arial", 11),
            bg=self.bg_card,
            fg=self.text_primary
        ).pack(anchor="w", padx=18, pady=(0, 14))

    def format_matches(self, label, matches):
        if matches:
            return f"{label}: " + ", ".join(matches)
        return f"{label}: None"

    def _get_alert_text(self, risk_level):
        if risk_level == "SCAM":
            return "Immediate warning triggered"
        if risk_level == "SUSPICIOUS":
            return "Suspicious activity detected"
        return "No active alert"

    def _get_recommendation(self, risk_level, risk_score):
        if risk_level == "SCAM" or risk_score >= 75:
            return "Recommendation: Warn user immediately and advise call termination"
        if risk_level == "SUSPICIOUS" or risk_score >= 45:
            return "Recommendation: Ask user to verify caller identity before continuing"
        return "Recommendation: Continue monitoring"

    def _get_severity(self, risk_level, risk_score):
        if risk_level == "SCAM" or risk_score >= 75:
            return "Threat Severity: High"
        if risk_level == "SUSPICIOUS" or risk_score >= 45:
            return "Threat Severity: Medium"
        return "Threat Severity: Low"

    def _risk_color(self, risk_level):
        return self.colors.get(risk_level, self.text_primary)

    def _start_scam_blink(self):
        if self._blink_job is not None:
            return
        self._blink_scam_mode()

    def _blink_scam_mode(self):
        self._scam_flash_on = not self._scam_flash_on

        if self._scam_flash_on:
            self.header.config(bg="#3A0D18")
            self.main.config(bg="#1A0B12")
            self.root.configure(bg="#1A0B12")
            self.title_label.config(fg="#FF6B81", bg="#3A0D18")
            self.live_indicator.config(bg="#FF4D6D")
        else:
            self.header.config(bg=self.bg_header)
            self.main.config(bg=self.bg_main)
            self.root.configure(bg=self.bg_main)
            self.title_label.config(fg=self.accent, bg=self.bg_header)
            self.live_indicator.config(bg="#7C3AED")

        self._blink_job = self.root.after(450, self._blink_scam_mode)

    def _stop_scam_blink(self):
        if self._blink_job is not None:
            self.root.after_cancel(self._blink_job)
            self._blink_job = None

        self._scam_flash_on = False
        self.header.config(bg=self.bg_header)
        self.main.config(bg=self.bg_main)
        self.root.configure(bg=self.bg_main)
        self.title_label.config(fg=self.accent, bg=self.bg_header)
        self.live_indicator.config(bg="#7C3AED")

    def update_dashboard(self, result_data):
        risk_level = result_data.get("risk_level", "SAFE")
        risk_score = result_data.get("risk_score", 0)
        transcript = result_data.get("transcript") or "[No speech detected]"
        analysis = result_data.get("analysis", {})
        nlp_result = result_data.get("nlp_result", {"label": "N/A", "confidence": 0.0})
        window = result_data.get("window", 0)

        scam_matches = analysis.get("scam_matches", [])
        urgency_matches = analysis.get("urgency_matches", [])
        threat_matches = analysis.get("threat_matches", [])

        total_hits = len(scam_matches) + len(urgency_matches) + len(threat_matches)
        color = self._risk_color(risk_level)

        self.status_var.set(risk_level)
        self.score_var.set(f"{risk_score}/100")
        self.alert_var.set(self._get_alert_text(risk_level))
        self.transcript_var.set(transcript)
        self.nlp_var.set(f"Prediction: {nlp_result['label']}")
        self.confidence_var.set(f"Confidence: {nlp_result['confidence']:.2f}")
        self.keyword_count_var.set(f"Keyword Hits: {total_hits}")
        self.window_var.set(f"Window: {window}")
        self.call_state_var.set("Call State: Live Detection Active")
        self.recommendation_var.set(self._get_recommendation(risk_level, risk_score))
        self.severity_var.set(self._get_severity(risk_level, risk_score))

        self.scam_var.set(self.format_matches("Scam Keywords", scam_matches))
        self.urgency_var.set(self.format_matches("Urgency Keywords", urgency_matches))
        self.threat_var.set(self.format_matches("Threat Keywords", threat_matches))

        self.risk_meter_label.config(text=f"{risk_score}%")
        self.risk_meter_label.config(fg=color)
        self.progress["value"] = risk_score

        style = ttk.Style()
        style.configure(
            "Vani.Horizontal.TProgressbar",
            background=color,
            lightcolor=color,
            darkcolor=color
        )

        self.history_box.config(state="normal")
        self.history_box.insert(
            "end",
            f"[Window {window}] STATUS: {risk_level} | SCORE: {risk_score}/100\n"
            f"Transcript: {transcript}\n"
            f"Prediction: {nlp_result['label']} | Confidence: {nlp_result['confidence']:.2f}\n"
            f"Scam: {', '.join(scam_matches) if scam_matches else 'None'}\n"
            f"Urgency: {', '.join(urgency_matches) if urgency_matches else 'None'}\n"
            f"Threat: {', '.join(threat_matches) if threat_matches else 'None'}\n"
            f"{self._get_recommendation(risk_level, risk_score)}\n"
            f"{'=' * 90}\n"
        )
        self.history_box.see("end")
        self.history_box.config(state="disabled")

        if risk_level == "SCAM":
            self._start_scam_blink()
        else:
            self._stop_scam_blink()

        self.root.update_idletasks()
        self.root.update()

        if risk_level in ["SCAM", "SUSPICIOUS"]:
            show_alert(self.root, risk_level, risk_score)
        else:
            reset_alert_state()

    def run(self):
        self.root.mainloop()