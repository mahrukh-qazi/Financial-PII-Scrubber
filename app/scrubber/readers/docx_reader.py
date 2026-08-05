from pathlib import Path
from docx import Document
from app.scrubber.readers.base import BaseReader


class DocxReader(BaseReader):
    """Reads .docx files, including text inside tables (statements often use tables)."""

    def read(self, file_path: Path) -> str:
        document = Document(str(file_path))
        lines = []

        # Paragraph text (normal prose in the doc)
        for paragraph in document.paragraphs:
            if paragraph.text.strip():
                lines.append(paragraph.text)

        # Table text (bank statements often present transactions in tables)
        for table in document.tables:
            for row in table.rows:
                cells_text = [cell.text.strip() for cell in row.cells]
                lines.append(" ".join(cells_text))

        return "\n".join(lines)