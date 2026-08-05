from abc import ABC, abstractmethod
from pathlib import Path


class BaseReader(ABC):
    """
    Contract that every file reader must implement.

    Why an interface: the rest of the system (factory, folder_reader,
    and eventually the scrubbing engine) should never need to know
    HOW a file was read — only that calling .read(path) returns text.
    This lets us add support for new file types later without touching
    any existing code.
    """

    @abstractmethod
    def read(self, file_path: Path) -> str:
        """
        Extract raw text content from a single file.

        Args:
            file_path: Path to the file to read.

        Returns:
            The extracted text as a single string.

        Raises:
            Exception: subclasses may raise on unreadable/corrupt files;
            the caller (folder_reader) is responsible for handling that.
        """
        raise NotImplementedError