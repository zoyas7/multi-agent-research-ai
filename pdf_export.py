from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

from reportlab.lib.pagesizes import letter


def create_pdf(report_text, filename="research_report.pdf"):

    doc = SimpleDocTemplate(
        filename,
        pagesize=letter
    )

    styles = getSampleStyleSheet()

    story = []

    lines = report_text.split("\n")

    for line in lines:

        if line.strip() == "":
            continue

        para = Paragraph(
            line,
            styles["BodyText"]
        )

        story.append(para)

        story.append(Spacer(1, 12))

    doc.build(story)

    return filename