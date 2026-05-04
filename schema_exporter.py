from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
import os
from datetime import datetime

class NumberedCanvas(canvas.Canvas):
    """Custom canvas class to add page numbers to PDF"""

    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_number(self, total):
        self.setFont("Helvetica", 9)
        self.drawRightString(580, 15, f"Page {self._pageNumber} of {total}")

def export_pdf(schema, erd_images, index_map, output_path):
    """
    Export schema documentation to PDF

    Args:
        schema: Schema dictionary
        erd_images: List of ERD image file paths
        index_map: Mapping of tables to ERD part numbers
        output_path: Output PDF file path
    """
    styles = getSampleStyleSheet()
    story = []

    # Cover Page
    story.append(Paragraph("<b>STRING-like Database Schema</b>", styles["Title"]))
    story.append(Spacer(1, 24))
    story.append(Paragraph("Automatically generated ERD schema documentation", styles["Normal"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles["Normal"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph(f"Total tables: {len(schema)}", styles["Normal"]))
    story.append(PageBreak())

    # Index Page
    story.append(Paragraph("<b>Index</b>", styles["Heading1"]))
    story.append(Spacer(1, 12))

    for table in sorted(index_map.keys()):
        part = index_map[table]
        page_num = 2 + part  # Cover + Index + ERD parts
        story.append(Paragraph(f"{table} — Part {part} (Page {page_num})", styles["Normal"]))

    story.append(PageBreak())

    # ERD Pages
    for idx, erd_image in enumerate(erd_images, start=1):
        story.append(Paragraph(f"<b>ERD - Part {idx}</b>", styles["Heading1"]))
        story.append(Spacer(1, 12))

        # Check if image exists before adding
        if os.path.exists(erd_image):
            try:
                # Add image with proper sizing
                img = Image(erd_image, width=7*inch, height=5*inch)
                story.append(img)
            except Exception as e:
                story.append(Paragraph(f"Error loading image: {e}", styles["Normal"]))
        else:
            story.append(Paragraph(f"Image not found: {erd_image}", styles["Normal"]))

        story.append(PageBreak())

    # Table Details Section
    story.append(Paragraph("<b>Table Details</b>", styles["Heading1"]))
    story.append(Spacer(1, 12))

    for table, info in schema.items():
        story.append(Paragraph(f"<b>{table}</b>", styles["Heading2"]))
        story.append(Spacer(1, 6))

        # List all columns
        for col in info["columns"]:
            text = f"• {col['name']} ({col['type']})"
            if col["pk"]:
                text += " [PK]"
            story.append(Paragraph(text, styles["Normal"]))

        # List foreign keys if any
        if info["foreign_keys"]:
            story.append(Spacer(1, 6))
            story.append(Paragraph("<i>Foreign Keys:</i>", styles["Normal"]))
            for fk in info["foreign_keys"]:
                story.append(Paragraph(f"• {fk['column']} → {fk['ref_table']}({fk['ref_column']})", styles["Normal"]))

        story.append(Spacer(1, 12))

    # Notes Section
    story.append(PageBreak())
    story.append(Paragraph("<b>Notes</b>", styles["Heading2"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        "• Not all connections are shown here (for readability).<br/>"
        "• The database is designed for speed: no constraints, nor triggers.<br/>"
        "• Tables may be heavily de-normalized (i.e. redundant).<br/>"
        "• Identifiers are numericals; stable until major version changes.<br/>"
        "• Species identifiers refer to taxon-identifiers at NCBI.<br/>"
        "• Dashed lines indicate cross-part relationships.",
        styles["Normal"]
    ))

    # Build PDF
    doc = SimpleDocTemplate(output_path, pagesize=letter)
    doc.build(story, canvasmaker=NumberedCanvas)

    print(f"PDF exported successfully: {output_path}")
