from app.server.mcp_server import mcp
# Importing tools registers them with the MCP server.
from app.tools.create_tools import (create_folder,
                                     save_document,
                                     read_file,
                                     rename_file,
                                     delete_file,
                                     list_directory,
                                     search_file)
if __name__ == "__main__":
    mcp.run(transport="stdio")
    mcp.add_tool(create_folder)
    mcp.add_tool(save_document)
    mcp.add_tool(read_file)
    mcp.add_tool(rename_file)
    mcp.add_tool(delete_file)
    mcp.add_tool(list_directory)
    mcp.add_tool(search_file)