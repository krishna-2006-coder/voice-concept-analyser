def evaluate_understanding(similarity, filler_ratio, audio):
    """
    Calculates an understanding score and classification based on
    semantic similarity, filler word usage, and audio quality metrics.

    Args:
        similarity (float): Semantic similarity score (0 to 1).
        filler_ratio (float): Filler word ratio (0 to 1).
        audio (dict): Audio features dict with 'pause_ratio' and 'rms_energy'.

    Returns:
        tuple: (score, understanding_level, color_code)
    """
    score = 0
    score += 50 if similarity > 0.7 else 30 if similarity > 0.4 else 10
    score += 20 if filler_ratio < 0.05 else 10
    score += 15 if audio["pause_ratio"] < 0.25 else 5
    score += 15 if audio["rms_energy"] > 0.01 else 5

    # Safeguard: very low semantic similarity means the explanation is off-topic
    # or unintelligible, regardless of audio quality. Cap the score accordingly.
    if similarity < 0.15:
        score = min(score, 40)

    if score >= 80:
        return score, "Strong Understanding", "#2ecc71"
    elif score >= 50:
        return score, "Moderate Understanding", "#f39c12"
    return score, "Poor Understanding", "#e74c3c"