import os
import subprocess

FFMPEG_PATH = r"C:\ffmpeg-8.1-essentials_build\bin\ffmpeg.exe"


def convert_to_wav(input_path: str) -> str:
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    if not os.path.exists(FFMPEG_PATH):
        raise RuntimeError(f"FFmpeg not found at: {FFMPEG_PATH}")

    output_path = os.path.splitext(input_path)[0] + "_converted.wav"

    command = [
        FFMPEG_PATH,
        "-y",
        "-i", input_path,
        "-ac", "1",
        "-ar", "16000",
        "-sample_fmt", "s16",
        output_path
    ]

    try:
        subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"ffmpeg conversion failed:\n{e.stderr.decode(errors='ignore')}")

    return output_path