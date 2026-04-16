from faster_whisper import WhisperModel

# CPU-friendly configuration
model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)

def transcribe_with_whisper(audio_path: str) -> str:
    segments, _ = model.transcribe(audio_path, beam_size=5,language="en",vad_filter=True)

    full_text = []
    for segment in segments:
        text = segment.text.strip()
        if text:
            full_text.append(text)

    return " ".join(full_text).strip()