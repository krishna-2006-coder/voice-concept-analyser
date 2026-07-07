from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle


def generate_report(reference_text, transcript, waveform_path, metrics, output_path="reports/evaluation_report.pdf"):
    """
    Generates a PDF report summarizing the concept evaluation.

    Args:
        reference_text (str): The reference concept explanation.
        transcript (str): The student's transcribed explanation.
        waveform_path (str): Path to the waveform image.
        metrics (dict): {
            "semantic_similarity": float,
            "filler_word_ratio": float,
            "pause_ratio": float,
            "rms_energy": float,
            "final_score": int,
            "understanding_level": str
        }
        output_path (str): Where to save the PDF.

    Returns:
        str: Path to the saved PDF report.
    """
    doc = SimpleDocTemplate(output_path, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    heading_style = ParagraphStyle(
        "Heading", parent=styles["Heading2"], spaceAfter=10
    )
    body_style = styles["BodyText"]

    story.append(Paragraph("Reference Concept", heading_style))
    story.append(Paragraph(reference_text, body_style))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("Student Transcription", heading_style))
    story.append(Paragraph(transcript, body_style))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("Audio Visualization", heading_style))
    story.append(Image(waveform_path, width=5.5 * inch, height=2 * inch))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph("Evaluation Summary", heading_style))
    table_data = [
        ["Metric", "Value"],
        ["Semantic Similarity", f'{metrics["semantic_similarity"]}'],
        ["Filler Word Ratio", f'{metrics["filler_word_ratio"]}'],
        ["Pause Ratio", f'{metrics["pause_ratio"]}'],
        ["Confidence (Energy)", f'{metrics["rms_energy"]}'],
        ["Final Score", f'{metrics["final_score"]}/100'],
        ["Understanding Level", metrics["understanding_level"]],
    ]
    table = Table(table_data, colWidths=[2.5 * inch, 3 * inch])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2c3e50")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke),
    ]))
    story.append(table)

    doc.build(story)
    return output_path