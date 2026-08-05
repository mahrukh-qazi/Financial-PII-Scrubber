from pathlib import Path
from app.scrubber.readers.base import BaseReader


class TxtReader(BaseReader):
    """Reads plain .txt files."""

    def read(self, file_path: Path) -> str:
        # encoding="utf-8" with errors="replace" so one weird byte
        # doesn't crash the whole file read.
        return file_path.read_text(encoding="utf-8", errors="replace")