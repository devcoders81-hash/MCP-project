from pathlib import Path
import shutil

from app.config.logger import get_logger
from app.utils.validators import resolve_workspace_path

logger = get_logger(__name__)


class FileSystemService:
    """
    Business layer for all filesystem operations.
    """

    def create_folder(self, folder_path: str) -> str:
        path = resolve_workspace_path(folder_path)

        path.mkdir(parents=True, exist_ok=True)

        logger.info("Folder created: %s", path)

        return f"Folder created successfully: {folder_path}"

    def save_document(self, file_path: str, content: str) -> str:
        path = resolve_workspace_path(file_path)

        path.parent.mkdir(parents=True, exist_ok=True)

        path.write_text(content, encoding="utf-8")

        logger.info("Document saved: %s", path)

        return f"Document saved: {file_path}"

    def read_file(self, file_path: str) -> str:
        path = resolve_workspace_path(file_path)

        if not path.exists():
            raise FileNotFoundError(file_path)

        content = path.read_text(encoding="utf-8")

        logger.info("File read: %s", path)

        return content

    def rename_file(self, old_path: str, new_path: str) -> str:
        source = resolve_workspace_path(old_path)
        destination = resolve_workspace_path(new_path)

        source.rename(destination)

        logger.info(
            "Renamed %s -> %s",
            source,
            destination
        )

        return f"Renamed to {new_path}"

    def delete_file(self, file_path: str) -> str:
        path = resolve_workspace_path(file_path)

        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink()

        logger.info("Deleted: %s", path)

        return f"Deleted {file_path}"

    def list_directory(self, folder_path: str = "") -> list[str]:
        path = resolve_workspace_path(folder_path)

        return sorted(
            [item.name for item in path.iterdir()]
        )

    def search_file(self, keyword: str) -> list[str]:
        workspace = resolve_workspace_path("")

        matches = []

        for item in workspace.rglob("*"):
            if keyword.lower() in item.name.lower():
                matches.append(
                    str(item.relative_to(workspace))
                )

        return matches