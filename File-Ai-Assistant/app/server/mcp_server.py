from fastmcp import FastMCP

mcp = FastMCP(
    name="Filesystem Assistant",
    instructions="""
    You are an AI filesystem assistant.

    Available capabilities:

    - Read files
    - Save documents
    - Create folders
    - Rename files
    - Delete files
    - List directories
    - Search files
    """
)

