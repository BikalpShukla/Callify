import time
from audio.live_record import record_from_mic
from stt.transcriber import transcribe_audio
from detection.risk_engine import calculate_risk_score


def run_rolling_pipeline(chunk_duration=3, iterations=5):
    results = []

    print("Starting rolling scam detection pipeline...\n")

    for i in range(iterations):
        print(f"--- Window {i + 1}/{iterations} ---")

        audio_path = record_from_mic(
            output_path=f"data/sample_audio/window_{i+1}.wav",
            duration=chunk_duration
        )

        transcript = transcribe_audio(audio_path)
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

        results.append(result_data)

        print("Transcript:", transcript if transcript else "[No speech detected]")
        print("Risk Score:", result["risk_score"])
        print("Risk Level:", result["risk_level"])
        print("NLP Result:", result["nlp_result"])
        print("Analysis:", result["analysis"])
        print()

        time.sleep(0.5)

    return results