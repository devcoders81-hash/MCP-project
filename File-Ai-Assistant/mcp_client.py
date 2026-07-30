import sys
from contextlib import AsyncExitStack

from mcp import ClientSession
from mcp.client.stdio import (
    StdioServerParameters,
    stdio_client,
)


class MCPFileClient:
    """
    Wrapper around the MCP ClientSession.
    Responsible for:
    - Starting the MCP server
    - Managing the session
    - Listing tools
    - Calling tools
    """

    def __init__(self):
        self.exit_stack = AsyncExitStack()

        self.session: ClientSession | None = None

    async def connect(self):
        """
        Start the MCP server and initialize the session.
        """

        server = StdioServerParameters(
            command=sys.executable,
            args=["main.py"],
        )

        read_stream, write_stream = await self.exit_stack.enter_async_context(
            stdio_client(server)
        )

        self.session = await self.exit_stack.enter_async_context(
            ClientSession(
                read_stream,
                write_stream,
            )
        )

        await self.session.initialize()

        print("✅ Connected to MCP Server")

    async def list_tools(self):
        """
        Return all available tools.
        """

        tools = await self.session.list_tools()

        return tools.tools

    async def call_tool(
        self,
        tool_name: str,
        arguments: dict,
    ):
        """
        Execute any MCP Tool.
        """

        result = await self.session.call_tool(
            tool_name,
            arguments,
        )

        return result

    async def close(self):
        """
        Close all resources.
        """

        await self.exit_stack.aclose()

        print("🔒 Session Closed")