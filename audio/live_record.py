import os
import sounddevice as sd
import soundfile as sf


def record_from_mic(output_path="data/sample_audio/live_input.wav", duration=5, samplerate=16000):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    print(f"Recording for {duration} seconds...")
    audio = sd.rec(
        int(duration * samplerate),
        samplerate=samplerate,
        channels=1,
        dtype="int16"
    )
    sd.wait()
    sf.write(output_path, audio, samplerate)
    print(f"Saved recording to: {output_path}")

    return output_path