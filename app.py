import streamlit as st
import os
from speech_to_text import speech_to_text
from audio_utils import extract_audio_features, filler_word_ratio, save_waveform
from semantic_eval import semantic_similarity
from scoring_engine import evaluate_understanding
from report_generator import generate_report

st.set_page_config(
    page_title="Voice-Based Concept Understanding Analyser",
    page_icon="🎙️",
    layout="wide"
)

st.title("🎙️ Voice-Based Concept Understanding Analyser (VBCUA)")
st.markdown("Automated evaluation of spoken conceptual explanations using AI.")
st.divider()

# --- Session state initialization ---
if "transcript" not in st.session_state:
    st.session_state.transcript = None
if "metrics" not in st.session_state:
    st.session_state.metrics = None
if "waveform_path" not in st.session_state:
    st.session_state.waveform_path = None
if "reference_text" not in st.session_state:
    st.session_state.reference_text = (
        "Machine Learning is a subset of artificial intelligence that allows "
        "systems to learn patterns from data and improve performance without "
        "being explicitly programmed."
    )

# --- Layout: upload + reference concept ---
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Upload Student Audio (WAV)")
    uploaded_file = st.file_uploader("Choose an audio file", type=["wav", "mp3", "m4a"])

with col2:
    st.subheader("Concept Reference")
    st.session_state.reference_text = st.text_area(
        "Reference explanation", value=st.session_state.reference_text, height=150
    )

if uploaded_file is None:
    st.info("Upload an audio file to begin analysis.")
else:
    # Save uploaded file temporarily
    temp_audio_path = os.path.join("data", uploaded_file.name)
    os.makedirs("data", exist_ok=True)
    with open(temp_audio_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    file_size_mb = uploaded_file.size / (1024 * 1024)
    st.audio(uploaded_file)

    if file_size_mb > 10:
        st.warning("⚠️ Large audio file detected. Processing may take a few minutes. For best results, keep recordings under 2 minutes.")

    if st.button("Analyze Concept Understanding"):
        with st.spinner("Processing and evaluating..."):
            transcript = speech_to_text(temp_audio_path)
            audio_features = extract_audio_features(temp_audio_path)
            filler = filler_word_ratio(transcript)
            similarity = semantic_similarity(transcript, st.session_state.reference_text)
            score, level, color = evaluate_understanding(similarity, filler, audio_features)
            waveform_img = save_waveform(temp_audio_path)

            st.session_state.transcript = transcript
            st.session_state.waveform_path = waveform_img
            st.session_state.metrics = {
                "semantic_similarity": similarity,
                "filler_word_ratio": filler,
                "pause_ratio": audio_features["pause_ratio"],
                "rms_energy": audio_features["rms_energy"],
                "final_score": score,
                "understanding_level": level,
                "color": color
            }

    # --- Display results if available ---
    if st.session_state.transcript and st.session_state.metrics:
        st.success("Analysis Completed")
        metrics = st.session_state.metrics

        result_col1, result_col2 = st.columns(2)

        with result_col1:
            st.subheader("Transcribed Explanation")
            st.write(st.session_state.transcript)

        with result_col2:
            st.subheader("Final Evaluation")
            st.markdown(f"**Understanding Score:** {metrics['final_score']}/100")
            st.markdown(
                f"<span style='color:{metrics['color']}; font-size:20px; font-weight:bold;'>"
                f"{metrics['understanding_level']}</span>",
                unsafe_allow_html=True
            )

        m1, m2, m3 = st.columns(3)
        m1.metric("Semantic Similarity", metrics["semantic_similarity"])
        m2.metric("Filler Word Ratio", metrics["filler_word_ratio"])
        m3.metric("Confidence (Energy)", metrics["rms_energy"])

        st.subheader("Audio Visualization")
        st.image(st.session_state.waveform_path)

        if st.button("Generate PDF Report"):
            pdf_path = generate_report(
                reference_text=st.session_state.reference_text,
                transcript=st.session_state.transcript,
                waveform_path=st.session_state.waveform_path,
                metrics=metrics
            )
            with open(pdf_path, "rb") as f:
                st.download_button(
                    "Download PDF Report",
                    data=f,
                    file_name="evaluation_report.pdf",
                    mime="application/pdf"
                )