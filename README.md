# VBCUA - Voice-Based Concept Understanding Analyser

VBCUA is an AI-powered web application that evaluates how effectively a person understands and explains conceptual topics through spoken communication. It combines speech-to-text transcription, semantic similarity analysis, and audio feature extraction to generate a comprehensive understanding score with a downloadable PDF report.

## Features

- Speech-to-Text Transcription - powered by OpenAI Whisper
- Semantic Similarity Scoring - compares spoken explanations to a reference concept using Sentence-BERT embeddings and cosine similarity
- Audio Feature Analysis - extracts pause ratio, RMS energy (confidence), and filler word usage using Librosa
- Understanding Score and Classification - combines all metrics into a final score (0-100) and a qualitative rating: Strong / Moderate / Poor Understanding
- Waveform Visualization - visual representation of the audio signal
- Downloadable PDF Reports - includes transcript, reference concept, waveform, and evaluation summary
- Interactive Streamlit Dashboard - clean, responsive UI for uploading audio and reviewing results

## Tech Stack

| Component | Technology |
|---|---|
| Speech Recognition | OpenAI Whisper |
| Semantic Similarity | Sentence-BERT |
| Audio Processing | Librosa |
| PDF Generation | ReportLab |
| Web Interface | Streamlit |
| Language | Python 3.10+ |

## Project Structure

VBCUA/
- app.py - Streamlit front-end and main application logic
- audio_utils.py - Audio loading and feature extraction utilities
- speech_to_text.py - Whisper-based transcription logic
- semantic_eval.py - Semantic similarity computation using Sentence-BERT
- scoring_engine.py - Understanding score calculation and classification
- report_generator.py - PDF report generation using ReportLab
- utils/config.py - Configuration constants
- requirements.txt - Python dependencies

## Setup Instructions

### Prerequisites

- Python 3.10 or higher
- FFmpeg installed and added to your system PATH (required by Whisper for audio decoding)

### Installation

1. Clone the repository
git clone https://github.com/krishna-2006-coder/voice-concept-analyser.git
cd voice-concept-analyser

2. Create and activate a virtual environment
python -m venv vbcu_env
vbcu_env\Scripts\Activate.ps1

3. Install dependencies
python -m pip install -r requirements.txt

4. Run the application
streamlit run app.py

5. Open your browser to http://localhost:8501

## How It Works

1. Upload a spoken audio explanation of a concept (WAV, MP3, or M4A)
2. Whisper transcribes the audio into text
3. Sentence-BERT computes semantic similarity between the transcript and a reference concept explanation
4. Librosa extracts audio quality metrics (pause ratio, energy, filler word usage)
5. The scoring engine combines all metrics into a final understanding score and classification
6. Results are displayed with a waveform visualization and can be exported as a PDF report

## Scoring Methodology

The final score (0-100) is calculated from:

- Semantic Similarity (up to 50 points) - how closely the explanation matches the reference concept
- Filler Word Usage (up to 20 points) - penalizes excessive use of filler words
- Pause Ratio (up to 15 points) - rewards fluent, continuous speech
- Confidence/Energy (up to 15 points) - rewards clear, confident vocal delivery

A safeguard caps the score at 40 (Poor Understanding) when semantic similarity falls below 0.15, ensuring off-topic or unintelligible explanations are not scored favorably regardless of audio quality.

## Notes

- The Whisper "base" model is used by default, prioritizing transcription accuracy over processing speed
- For best performance, keep recordings under 2 minutes
- Models are cached using Streamlit's cache_resource decorator to avoid reloading on every interaction

## License

This project is open source and available for educational use.
