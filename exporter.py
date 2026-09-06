from docx import Document
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def export_txt(content, output_path):

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(content)

    return output_path


def export_docx(title, content, output_path):

    document = Document()

    document.add_heading(title, level=1)

    document.add_paragraph(content)

    document.save(output_path)

    return output_path


def export_pdf(title, content, output_path):

    pdf = SimpleDocTemplate(output_path)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph(title, styles["Title"]))
    elements.append(Spacer(1, 12))
    elements.append(Paragraph(content.replace("\n", "<br/>"), styles["BodyText"]))

    pdf.build(elements)

    return output_path


def generate_notes(result):

    notes = []

    notes.append("SUMMARY")
    notes.append(result["summary"])

    notes.append("\nKEY POINTS")

    for point in result["key_points"]:
        notes.append(f"• {point}")

    notes.append("\nDEFINITIONS")

    for definition in result["definitions"]:
        notes.append(f"• {definition}")

    notes.append("\nFLASHCARDS")

    for card in result["flashcards"]:
        notes.append(f"Q: {card['question']}")
        notes.append(f"A: {card['answer']}")
        notes.append("")

    notes.append("\nMCQs")

    for mcq in result["mcqs"]:
        notes.append(mcq["question"])

        for option in mcq["options"]:
            notes.append(f"- {option}")

        notes.append(f"Answer: {mcq['answer']}")
        notes.append("")

    return "\n".join(notes)