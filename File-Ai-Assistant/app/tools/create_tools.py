from app.server.mcp_server import mcp
from app.services.filesystem_service import FileSystemService

service = FileSystemService()


@mcp.tool
def create_folder(folder_path: str) -> str:
    """
    Create a new folder inside the workspace.

    Args:
        folder_path: Relative folder path.

    Returns:
        Success message.
    """

    return service.create_folder(folder_path)

@mcp.tool
def save_document(
    file_path: str,
    content: str
) -> str:
    """
    Save a document.
    """

    return service.save_document(
        file_path,
        content
    )

@mcp.tool
def read_file(
    file_path: str
) -> str:
    """
    Read file contents.
    """

    return service.read_file(file_path)

@mcp.tool
def rename_file(
    old_path: str,
    new_path: str
) -> str:

    return service.rename_file(
        old_path,
        new_path
    )

@mcp.tool
def delete_file(
    file_path: str
) -> str:

    return service.delete_file(file_path)

@mcp.tool
def list_directory(
    folder_path: str = ""
) -> list[str]:

    return service.list_directory(folder_path)


@mcp.tool
def search_file(
    keyword: str
) -> list[str]:

    return service.search_file(keyword)