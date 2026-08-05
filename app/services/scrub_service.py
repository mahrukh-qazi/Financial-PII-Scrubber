from pathlib import Path

from app.scrubber.engine import scrub_folder
from app.database.database import SessionLocal
from app.models.document import Document


def process_folder(folder_path: str):
    """
    Scrub a folder, save the scrubbed output to a file,
    then store it in PostgreSQL.
    """

    scrubbed_text = scrub_folder(Path(folder_path))

    # ---------- Save output file ----------
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "scrubbed_output.txt"

    output_file.write_text(
        scrubbed_text,
        encoding="utf-8"
    )
    # --------------------------------------

    db = SessionLocal()

    try:
        document = Document(
            scrubbed_text=scrubbed_text,
            source_file_count=len(list(Path(folder_path).iterdir()))
        )

        db.add(document)
        db.commit()
        db.refresh(document)

        return document

    finally:
        db.close()