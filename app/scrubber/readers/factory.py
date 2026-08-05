from pathlib import Path
from app.scrubber.readers.base import BaseReader
from app.scrubber.readers.txt_reader import TxtReader
from app.scrubber.readers.csv_reader import CsvReader
from app.scrubber.readers.docx_reader import DocxReader
from app.scrubber.readers.pdf_reader import PdfReader


# Extension -> reader instance. Adding a new format later = one new
# line here + one new reader file. Nothing else changes.
_READERS: dict[str, BaseReader] = {
    ".txt": TxtReader(),
    ".csv": CsvReader(),
    ".docx": DocxReader(),
    ".pdf": PdfReader(),
}


def get_reader_for(file_path: Path) -> BaseReader:
    """
    Return the correct reader for a given file, based on its extension.

    Raises:
        ValueError: if the file extension isn't supported.
    """
    extension = file_path.suffix.lower()
    reader = _READERS.get(extension)
    if reader is None:
        raise ValueError(f"No reader registered for file type: {extension}")
    return reader