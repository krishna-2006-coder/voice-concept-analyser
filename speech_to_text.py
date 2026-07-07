import streamlit as st
import whisper
import os

@st.cache_resource
def load_model(model_size="base"):
    """Load and cache the Whisper model using Streamlit's resource cache."""
    return whisper.load_model(model_size)

def speech_to_text(audio_path, model_size="base"):
    """
    Transcribes an audio file into text using OpenAI Whisper.

    Args:
        audio_path (str): Path to the audio file (WAV, MP3, M4A).
        model_size (str): Whisper model size to use.

    Returns:
        str: The transcribed text.
    """
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    model = load_model(model_size)
    result = model.transcribe(audio_path)
    return result["text"].strip()