import librosa
import numpy as np
import matplotlib.pyplot as plt
import re


def extract_audio_features(audio_path):
    """
    Extracts audio-level features: pause ratio and RMS energy.

    Args:
        audio_path (str): Path to the audio file.

    Returns:
        dict: {
            "pause_ratio": float,
            "rms_energy": float,
            "duration_sec": float
        }
    """
    y, sr = librosa.load(audio_path, sr=None)
    duration = librosa.get_duration(y=y, sr=sr)

    # RMS energy
    rms = librosa.feature.rms(y=y)[0]
    rms_energy = float(np.mean(rms))

    # Pause detection: frames below a silence threshold
    intervals = librosa.effects.split(y, top_db=30)
    voiced_duration = sum((end - start) for start, end in intervals) / sr
    pause_ratio = 1 - (voiced_duration / duration) if duration > 0 else 0

    return {
        "pause_ratio": round(pause_ratio, 4),
        "rms_energy": round(rms_energy, 6),
        "duration_sec": round(duration, 2)
    }


def filler_word_ratio(transcript):
    """
    Computes the ratio of filler words (um, uh, like) to total words.

    Args:
        transcript (str): Transcribed text.

    Returns:
        float: Filler word ratio.
    """
    filler_words = ["um", "uh", "like", "you know", "so", "actually"]
    words = re.findall(r"\b\w+\b", transcript.lower())
    total_words = len(words)

    if total_words == 0:
        return 0.0

    filler_count = sum(words.count(fw) for fw in filler_words)
    return round(filler_count / total_words, 4)


def save_waveform(audio_path, output_path="reports/waveform.png"):
    """
    Generates and saves a waveform image from the audio file.

    Args:
        audio_path (str): Path to the audio file.
        output_path (str): Where to save the waveform image.

    Returns:
        str: Path to the saved waveform image.
    """
    y, sr = librosa.load(audio_path, sr=None)

    plt.figure(figsize=(10, 3))
    librosa.display.waveshow(y, sr=sr)
    plt.title("Audio Waveform")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

    return output_path