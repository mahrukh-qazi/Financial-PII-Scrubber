import csv
from pathlib import Path
from app.scrubber.readers.base import BaseReader


class CsvReader(BaseReader):
    """
    Reads .csv files and flattens rows into readable text lines.

    We keep it simple: join each row's cells with a space, one row per line.
    This is intentional — we want plain text output so the SAME PII regex
    patterns used on PDFs/DOCX/TXT also work on CSV content, without a
    separate "structured data" code path.
    """

    def read(self, file_path: Path) -> str:
        lines = []
        with file_path.open(newline="", encoding="utf-8", errors="replace") as f:
            reader = csv.reader(f)
            for row in reader:
                lines.append(" ".join(row))
        return "\n".join(lines)