#this is vosk trasncriber

# from utils.audio_converter import convert_to_wav
# from stt.vosk_engine import transcribe_wav_file


# def transcribe_audio(audio_path: str) -> str:
#     wav_path = convert_to_wav(audio_path)
#     return transcribe_wav_file(wav_path)


#this is whisper transcriber

from utils.audio_converter import convert_to_wav
from stt.whisper_engine import transcribe_with_whisper


def transcribe_audio(audio_path: str) -> str:
    wav_path = convert_to_wav(audio_path)
    return transcribe_with_whisper(wav_path)