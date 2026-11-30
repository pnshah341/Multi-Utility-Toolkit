"""Custom module containing basic text-file operations."""

from pathlib import Path


def _safe_path(filename):
    """Keep files inside the project's data directory."""
    data_dir = Path(__file__).resolve().parent.parent / "data"
    data_dir.mkdir(exist_ok=True)
    name = Path(filename).name
    if not name:
        raise ValueError("A valid file name is required.")
    return data_dir / name


def create_file(filename):
    """Create an empty file if it does not already exist."""
    path = _safe_path(filename)
    path.touch(exist_ok=True)
    return path


def write_file(filename, content):
    """Write text to a file, replacing its previous content."""
    path = _safe_path(filename)
    path.write_text(content, encoding="utf-8")
    return path


def read_file(filename):
    """Return the complete text content of a file."""
    path = _safe_path(filename)
    if not path.exists():
        raise FileNotFoundError(f"{filename} does not exist.")
    return path.read_text(encoding="utf-8")


def append_file(filename, content):
    """Append text to a file."""
    path = _safe_path(filename)
    with path.open("a", encoding="utf-8") as file:
        file.write(content + "\n")
    return path


if __name__ == "__main__":
    print("file_utils module is ready to be imported.")
