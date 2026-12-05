"""
PiDog Final Show
Offline microphone speech recognition using Vosk.
"""

import json
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np
from vosk import Model, KaldiRecognizer


PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "vosk-model-small-en-us-0.15"

AUDIO_DEVICE = "plughw:2,0"
SAMPLE_RATE = 16000
RECORDING_CHANNELS = 2

_model = None


def _load_model():
    global _model

    if _model is None:
        if not MODEL_PATH.is_dir():
            raise FileNotFoundError(
                f"Vosk model not found: {MODEL_PATH}"
            )

        print("Loading offline English speech model...")
        _model = Model(str(MODEL_PATH))
        print("Speech recognition ready.")

    return _model


def listen_and_transcribe(duration=8):
    """Record microphone audio and return recognized speech."""

    audio_path = None

    try:
        model = _load_model()

        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False,
            dir="/tmp"
        ) as temp:
            audio_path = temp.name

        print(
            f"\n🎤 Listening for {duration} seconds. "
            "Please speak clearly!"
        )

        subprocess.run(
            [
                "arecord",
                "-q",
                "-D", AUDIO_DEVICE,
                "-f", "S16_LE",
                "-r", str(SAMPLE_RATE),
                "-c", str(RECORDING_CHANNELS),
                "-d", str(duration),
                "-t", "wav",
                audio_path
            ],
            check=True,
            capture_output=True,
            text=True
        )

        with wave.open(audio_path, "rb") as audio:
            channels = audio.getnchannels()
            rate = audio.getframerate()
            width = audio.getsampwidth()

            if rate != SAMPLE_RATE or width != 2:
                raise ValueError(
                    f"Unexpected audio format: "
                    f"{rate} Hz, {width * 8}-bit"
                )

            raw = audio.readframes(audio.getnframes())

        samples = np.frombuffer(raw, dtype=np.int16)

        if channels > 1:
            samples = samples.reshape(-1, channels)[:, 0]

        if samples.size == 0:
            return ""

        rms = float(
            np.sqrt(np.mean(samples.astype(np.float64) ** 2))
        )

        print(f"Microphone signal level: {rms:.1f}")

        if rms < 5:
            print("⚠️ Very little microphone audio detected.")
            return ""

        recognizer = KaldiRecognizer(model, SAMPLE_RATE)

        recognizer.AcceptWaveform(samples.tobytes())

        result = json.loads(recognizer.FinalResult())
        text = result.get("text", "").strip()

        print(f"\n📝 Recognized question: {text or '[No speech recognized]'}")

        return text

    except subprocess.CalledProcessError as error:
        print(f"⚠️ Microphone recording failed: {error.stderr}")
        return ""

    except Exception as error:
        print(f"⚠️ Speech recognition error: {error}")
        return ""

    finally:
        if audio_path:
            Path(audio_path).unlink(missing_ok=True)


if __name__ == "__main__":
    print("=== PIDOG VOICE INPUT TEST ===")

    question = listen_and_transcribe(duration=8)

    print("\nFinal transcription:")
    print(question or "No question recognized.")
