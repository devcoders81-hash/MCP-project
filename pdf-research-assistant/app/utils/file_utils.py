from pathlib import Path
import hashlib

def create_directory(path: Path):

    path.mkdir(
        parents=True,
        exist_ok=True
    )

def calculate_file_hash(file_path: Path) -> str:
    """
    Generate SHA256 hash for uploaded PDF.
    """

    sha = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(8192):
            sha.update(chunk)

    return sha.hexdigest()