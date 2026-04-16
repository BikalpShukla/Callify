# import os
# import wave
# from collections import deque

# from audio.live_record import record_from_mic
# from stt.transcriber import transcribe_audio
# from detection.risk_engine import calculate_risk_score


# def combine_wav_files(wav_files, output_path, sample_rate=16000):
#     frames = []

#     for file_path in wav_files:
#         with wave.open(file_path, "rb") as wf:
#             frames.append(wf.readframes(wf.getnframes()))

#     os.makedirs(os.path.dirname(output_path), exist_ok=True)

#     with wave.open(output_path, "wb") as out:
#         out.setnchannels(1)
#         out.setsampwidth(2)   # 16-bit PCM
#         out.setframerate(sample_rate)
#         for frame_data in frames:
#             out.writeframes(frame_data)

#     return output_path


# def run_rolling_system(total_windows=6, chunk_duration=3, rolling_size=3):
#     """
#     total_windows: total kitne 1-sec chunks lene hain
#     chunk_duration: har chunk kitne sec ka hoga
#     rolling_size: last kitne chunks combine karke analyze karna hai
#     """
#     chunk_queue = deque(maxlen=rolling_size)
#     results = []

#     print("Starting rolling detection system...\n")

#     for i in range(total_windows):
#         chunk_path = f"data/sample_audio/chunk_{i+1}.wav"

#         print(f"Recording chunk {i+1}/{total_windows} ...")
#         recorded_path = record_from_mic(
#             output_path=chunk_path,
#             duration=chunk_duration
#         )

#         chunk_queue.append(recorded_path)

#         # Jab tak enough chunks nahi ho, tab tak rolling window complete nahi
#         if len(chunk_queue) < rolling_size:
#             print(f"Waiting for more chunks... ({len(chunk_queue)}/{rolling_size})\n")
#             continue

#         combined_path = f"data/sample_audio/rolling_window_{i+1}.wav"
#         combine_wav_files(list(chunk_queue), combined_path)

#         transcript = transcribe_audio(combined_path)
#         result = calculate_risk_score(transcript)

#         result_data = {
#             "window": i + 1,
#             "audio_path": combined_path,
#             "transcript": transcript,
#             "risk_score": result["risk_score"],
#             "risk_level": result["risk_level"],
#             "analysis": result["analysis"],
#             "nlp_result": result["nlp_result"]
#         }

#         results.append(result_data)

#         print(f"--- Rolling Window {i+1} ---")
#         print("Transcript:", transcript if transcript else "[No speech detected]")
#         print("Risk Score:", result["risk_score"])
#         print("Risk Level:", result["risk_level"])
#         print("NLP Result:", result["nlp_result"])
#         print("Analysis:", result["analysis"])
#         print()

#     return results