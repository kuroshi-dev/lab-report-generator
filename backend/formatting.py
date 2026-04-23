from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Font settings
FONT_NAME = "Times New Roman"
FONT_SIZE = Pt(14)

# Line spacing
LINE_SPACING = 1.0

# Page margins (in points)
LEFT_MARGIN = Pt(56.7)
RIGHT_MARGIN = Pt(28.35)
TOP_MARGIN = Pt(28.35)
BOTTOM_MARGIN = Pt(28.35)

# Page size (A4)
PAGE_WIDTH = Pt(595.3)
PAGE_HEIGHT = Pt(841.9)

# Alignments
ALIGN_CENTER = WD_ALIGN_PARAGRAPH.CENTER
ALIGN_JUSTIFY = WD_ALIGN_PARAGRAPH.JUSTIFY
ALIGN_LEFT = WD_ALIGN_PARAGRAPH.LEFT

# Special indents
SIGNATURE_INDENT = Pt(290.6)

# Spacing
SPACE_BEFORE_FIRST_TITLE = Pt(30)
SPACE_BEFORE_ZVIT = Pt(130)


def apply_paragraph_format(paragraph, alignment, bold=False, space_before=None, left_indent=None):
    """Apply consistent formatting to a paragraph."""
    paragraph.alignment = alignment

    # Set font for all runs (if any exist)
    if paragraph.runs:
        for run in paragraph.runs:
            run.font.name = FONT_NAME
            run.font.size = FONT_SIZE
            run.font.bold = bold

    # Paragraph formatting
    paragraph.paragraph_format.line_spacing = LINE_SPACING

    if space_before:
        paragraph.paragraph_format.space_before = space_before

    if left_indent:
        paragraph.paragraph_format.left_indent = left_indent


def add_formatted_paragraph(doc, text, alignment, bold=False, space_before=None, left_indent=None):
    """Add a paragraph with formatting applied correctly."""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = FONT_SIZE
    run.font.bold = bold

    p.alignment = alignment
    p.paragraph_format.line_spacing = LINE_SPACING

    if space_before:
        p.paragraph_format.space_before = space_before

    if left_indent:
        p.paragraph_format.left_indent = left_indent

    return p
