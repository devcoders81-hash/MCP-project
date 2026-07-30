from pathlib import Path

from app.config.Settings import settings


def resolve_workspace_path(relative_path: str) -> Path:
    """
    Convert a relative workspace path into an absolute path
    while preventing directory traversal attacks.
    """

    workspace = settings.workspace_path.resolve()

    target = (workspace / relative_path).resolve()

    if workspace not in target.parents and target != workspace:
        raise ValueError("Access outside workspace is not allowed.")

    return target