# import os
# import queue
# import numpy as np
# import sounddevice as sd
# import soundfile as sf


# def record_until_silence(
#     output_path="data/sample_audio/silence_input.wav",
#     samplerate=16000,
#     channels=1,
#     chunk_duration=0.5,
#     silence_threshold=300,
#     max_silence_chunks=3,
#     max_total_duration=15
# ):
#     """
#     chunk_duration: ek chunk kitne sec ka hoga
#     silence_threshold: isse niche energy hui to silence maanenge
#     max_silence_chunks: kitne consecutive silent chunks ke baad stop
#     max_total_duration: safety stop
#     """

#     os.makedirs(os.path.dirname(output_path), exist_ok=True)

#     q = queue.Queue()
#     recorded_frames = []

#     silence_count = 0
#     speech_started = False

#     chunk_samples = int(samplerate * chunk_duration)
#     total_chunks_limit = int(max_total_duration / chunk_duration)

#     def callback(indata, frames, time, status):
#         if status:
#             print("Audio callback status:", status)
#         q.put(indata.copy())

#     print("🎤 Listening... bolna start karo")

#     with sd.InputStream(
#         samplerate=samplerate,
#         channels=channels,
#         dtype="int16",
#         callback=callback,
#         blocksize=chunk_samples
#     ):
#         processed_chunks = 0

#         while processed_chunks < total_chunks_limit:
#             chunk = q.get()
#             processed_chunks += 1

#             # audio energy
#             energy = np.abs(chunk).mean()

#             # speech detect
#             if energy > silence_threshold:
#                 speech_started = True
#                 silence_count = 0
#                 recorded_frames.append(chunk)
#                 print(f"Speech detected | energy={energy:.2f}")

#             else:
#                 if speech_started:
#                     silence_count += 1
#                     recorded_frames.append(chunk)
#                     print(f"Silence detected {silence_count}/{max_silence_chunks} | energy={energy:.2f}")
#                 else:
#                     print(f"Waiting for speech... | energy={energy:.2f}")

#             # speech start hone ke baad enough silence aayi -> stop
#             if speech_started and silence_count >= max_silence_chunks:
#                 print("🛑 Silence threshold reached. Stopping...")
#                 break

#     if not recorded_frames:
#         raise RuntimeError("No speech detected. Nothing was recorded.")

#     audio_data = np.concatenate(recorded_frames, axis=0)
#     sf.write(output_path, audio_data, samplerate)

#     print(f"✅ Saved recording to: {output_path}")
#     return output_path