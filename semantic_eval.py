import streamlit as st
from sentence_transformers import SentenceTransformer, util

@st.cache_resource
def load_model():
    """Load and cache the Sentence-BERT model using Streamlit's resource cache."""
    return SentenceTransformer('all-MiniLM-L6-v2')

def semantic_similarity(transcript, reference_text):
    """
    Computes semantic similarity between a student's transcript and a reference concept explanation.

    Args:
        transcript (str): The transcribed student explanation.
        reference_text (str): The reference/ideal concept explanation.

    Returns:
        float: Normalized similarity score between 0 and 1.
    """
    model = load_model()
    embeddings = model.encode([transcript, reference_text], convert_to_tensor=True)
    similarity_score = util.cos_sim(embeddings[0], embeddings[1]).item()
    normalized_score = max(0.0, min(1.0, similarity_score))
    return round(normalized_score, 4)