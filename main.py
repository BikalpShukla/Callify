from audio.live_record import record_from_mic
from stt.transcriber import transcribe_audio
from detection.risk_engine import calculate_risk_score
from ui.live_dashboard import LiveDashboard


def main():
    dashboard = LiveDashboard()

    total_windows = 6
    chunk_duration = 5

    for i in range(total_windows):
        print(f"\n Recording window {i + 1}/{total_windows} ...")
        audio_path = record_from_mic(
            output_path=f"data/sample_audio/window_{i+1}.wav",
            duration=chunk_duration
        )

        print(" Transcribing...")
        transcript = transcribe_audio(audio_path)

        print(" Analyzing...")
        result = calculate_risk_score(transcript)

        result_data = {
            "window": i + 1,
            "audio_path": audio_path,
            "transcript": transcript,
            "risk_score": result["risk_score"],
            "risk_level": result["risk_level"],
            "analysis": result["analysis"],
            "nlp_result": result["nlp_result"]
        }

        print("Transcript:", transcript if transcript else "[No speech detected]")
        print("Risk Score:", result["risk_score"])
        print("Risk Level:", result["risk_level"])
        print("NLP Result:", result["nlp_result"])

        dashboard.update_dashboard(result_data)

    dashboard.run()


if __name__ == "__main__":
    main()



