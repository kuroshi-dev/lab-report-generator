from docx import Document
from docx.shared import Pt
from io import BytesIO
from models import ReportData
from formatting import (
    add_formatted_paragraph,
    ALIGN_CENTER,
    ALIGN_JUSTIFY,
    ALIGN_LEFT,
    SPACE_BEFORE_FIRST_TITLE,
    SPACE_BEFORE_ZVIT,
    SIGNATURE_INDENT,
    PAGE_WIDTH,
    PAGE_HEIGHT,
    LEFT_MARGIN,
    RIGHT_MARGIN,
    TOP_MARGIN,
    BOTTOM_MARGIN,
    FONT_NAME,
    FONT_SIZE,
)


def generate_report(data: ReportData) -> BytesIO:
    """Generate a lab report document from the provided data."""
    doc = Document()

    # Set up page
    section = doc.sections[0]
    section.page_width = PAGE_WIDTH
    section.page_height = PAGE_HEIGHT
    section.left_margin = LEFT_MARGIN
    section.right_margin = RIGHT_MARGIN
    section.top_margin = TOP_MARGIN
    section.bottom_margin = BOTTOM_MARGIN

    # Add content
    add_title_page(doc, data)
    add_introduction(doc, data)
    add_main_sections(doc, data)
    add_questions(doc, data)

    # Save to BytesIO
    file_stream = BytesIO()
    doc.save(file_stream)
    file_stream.seek(0)

    return file_stream


def add_title_page(doc, data: ReportData):
    """Add the title page with university info and student details."""
    # University header
    add_formatted_paragraph(doc, "Міністерство освіти і науки України", ALIGN_CENTER, space_before=SPACE_BEFORE_FIRST_TITLE)
    add_formatted_paragraph(doc, "Центральноукраїнський національний технічний університет", ALIGN_CENTER)
    add_formatted_paragraph(doc, "Механіко-технологічний факультет", ALIGN_CENTER)

    # ZVIT title
    add_formatted_paragraph(doc, "ЗВІТ", ALIGN_CENTER, space_before=SPACE_BEFORE_ZVIT)
    add_formatted_paragraph(doc, f"ПРО ВИКОНАННЯ ЛАБОРАТОРНОЇ РОБОТИ № {data.lab_number}", ALIGN_CENTER)
    add_formatted_paragraph(doc, "з навчальної дисципліни", ALIGN_CENTER)
    add_formatted_paragraph(doc, f'"{data.discipline}"', ALIGN_CENTER)

    doc.add_paragraph()

    add_formatted_paragraph(doc, data.lab_title, ALIGN_CENTER)

    # Add some space
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph()

    # Student info (right-aligned block)
    add_formatted_paragraph(doc, "ВИКОНАВ", ALIGN_LEFT, left_indent=SIGNATURE_INDENT)
    add_formatted_paragraph(doc, f"студент академічної групи {data.group}", ALIGN_LEFT, left_indent=SIGNATURE_INDENT)
    add_formatted_paragraph(doc, data.student_name, ALIGN_LEFT, left_indent=SIGNATURE_INDENT)

    doc.add_paragraph()

    # Instructor info
    add_formatted_paragraph(doc, "ПЕРЕВІРИВ", ALIGN_LEFT, left_indent=SIGNATURE_INDENT)
    add_formatted_paragraph(doc, data.instructor_title, ALIGN_LEFT, left_indent=SIGNATURE_INDENT)
    add_formatted_paragraph(doc, data.instructor_name, ALIGN_LEFT, left_indent=SIGNATURE_INDENT)

    # City and year
    doc.add_paragraph()
    doc.add_paragraph()

    add_formatted_paragraph(doc, f"Кропивницький – {data.year}", ALIGN_CENTER)

    # Page break
    doc.add_page_break()


def add_introduction(doc, data: ReportData):
    """Add variant and goal section."""
    add_formatted_paragraph(doc, data.variant, ALIGN_JUSTIFY, bold=True)
    doc.add_paragraph()
    add_formatted_paragraph(doc, f"Мета роботи {data.goal}", ALIGN_JUSTIFY)
    doc.add_paragraph()


def add_main_sections(doc, data: ReportData):
    """Add main parts with placeholders for code and images."""
    for part in data.parts:
        # Part title
        add_formatted_paragraph(doc, f"ЧАСТИНА {part.number}. {part.title}", ALIGN_JUSTIFY, bold=True)
        doc.add_paragraph()

        # Description
        if part.description:
            add_formatted_paragraph(doc, part.description, ALIGN_JUSTIFY)
            doc.add_paragraph()

        # Code placeholders
        for i in range(part.code_sections):
            add_formatted_paragraph(doc, "[ВСТАВЬТЕ КОД ТУТ]", ALIGN_JUSTIFY, bold=True)
            add_formatted_paragraph(doc, f"Лістинг {i + 1}", ALIGN_JUSTIFY)
            doc.add_paragraph()

        # Image placeholders
        for i in range(part.image_sections):
            add_formatted_paragraph(doc, "[ВСТАВЬТЕ ИЗОБРАЖЕНИЕ ТУТ]", ALIGN_JUSTIFY, bold=True)
            add_formatted_paragraph(doc, f"Рисунок {i + 1}", ALIGN_JUSTIFY)
            doc.add_paragraph()

        doc.add_paragraph()


def add_questions(doc, data: ReportData):
    """Add control questions section."""
    # Section title
    add_formatted_paragraph(doc, "КОНТРОЛЬНІ ЗАПИТАННЯ", ALIGN_CENTER, bold=True)
    doc.add_paragraph()

    # Questions and answers
    for q in data.questions:
        # Question
        add_formatted_paragraph(doc, f"{q.number}. {q.question}", ALIGN_JUSTIFY, bold=True)
        doc.add_paragraph()

        # Answer
        add_formatted_paragraph(doc, q.answer, ALIGN_JUSTIFY)
        doc.add_paragraph()
