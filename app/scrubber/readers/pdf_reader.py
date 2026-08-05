from pathlib import Path
import pdfplumber
from app.scrubber.readers.base import BaseReader


class PdfReader(BaseReader):
    """Reads .pdf files, page by page."""

    def read(self, file_path: Path) -> str:
        lines = []
        with pdfplumber.open(str(file_path)) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    lines.append(text)
        return "\n".join(lines)