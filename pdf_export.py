from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def export_plan_to_pdf(plan):
    filename = "weekly_plan.pdf"
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("AI Study Planner Pro - Weekly Schedule", styles["Title"]))
    story.append(Spacer(1, 12))

    for day, tasks in plan.items():
        story.append(Paragraph(day, styles["Heading2"]))
        for task, hrs in tasks:
            story.append(Paragraph(f"- {task} ({hrs} hrs)", styles["Normal"]))
        story.append(Spacer(1, 10))

    doc.build(story)
    return filename
