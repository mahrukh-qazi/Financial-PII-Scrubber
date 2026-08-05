from pathlib import Path
from app.scrubber.readers.factory import get_reader_for


def read_folder(folder_path: Path) -> dict[str, str]:
    """
    Read every supported file in a folder and return raw text per file.

    Args:
        folder_path: Path to the folder containing statement files.

    Returns:
        A dict mapping filename -> raw extracted text.
        Files that fail to read are skipped (logged), not fatal —
        one corrupt file shouldn't kill the whole batch.
    """
    results: dict[str, str] = {}

    for file_path in sorted(folder_path.iterdir()):
        if not file_path.is_file():
            continue  # skip subdirectories

        try:
            reader = get_reader_for(file_path)
            results[file_path.name] = reader.read(file_path)
        except ValueError:
            # Unsupported file type (e.g. .DS_Store, .xlsx we don't support yet)
            print(f"[SKIPPED] {file_path.name}: unsupported file type")
        except Exception as e:
            # Corrupt/unreadable file — don't crash the whole batch
            print(f"[ERROR] {file_path.name}: failed to read ({e})")

    return results