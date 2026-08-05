from pathlib import Path
from app.scrubber.readers.folder_reader import read_folder
from app.scrubber.detectors.redactor import redact


def scrub_folder(folder_path: Path) -> str:
    """
    Read every file in a folder, redact PII from each individually, and
    combine the results into ONE string with a per-file header —
    satisfying the assignment's "folder in, one string out" requirement.
    """
    raw_files = read_folder(folder_path)

    sections = []
    for filename, raw_text in raw_files.items():
        scrubbed_text = redact(raw_text)
        sections.append(f"---- File: {filename} ----\n{scrubbed_text}")

    return "\n\n".join(sections)