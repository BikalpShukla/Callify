# import json
# import wave
# from vosk import Model, KaldiRecognizer

# MODEL_PATH = "models/vosk-model"


# def transcribe_wav_file(audio_path: str) -> str:
#     wf = wave.open(audio_path, "rb")

#     if wf.getnchannels() != 1:
#         raise ValueError("Audio file must be mono (1 channel).")
#     if wf.getsampwidth() != 2:
#         raise ValueError("Audio file must be 16-bit PCM.")
#     if wf.getcomptype() != "NONE":
#         raise ValueError("Audio file must be uncompressed PCM WAV.")

#     model = Model(MODEL_PATH)
#     recognizer = KaldiRecognizer(model, wf.getframerate())

#     full_text = []

#     while True:
#         data = wf.readframes(4000)
#         if len(data) == 0:
#             break

#         if recognizer.AcceptWaveform(data):
#             result = json.loads(recognizer.Result())
#             text = result.get("text", "").strip()
#             if text:
#                 full_text.append(text)

#     final_result = json.loads(recognizer.FinalResult())
#     final_text = final_result.get("text", "").strip()
#     if final_text:
#         full_text.append(final_text)

#     wf.close()
#     return " ".join(full_text).strip()