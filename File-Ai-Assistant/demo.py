import asyncio
from http import client
from unittest import result

from mcp_client import MCPFileClient


async def main():

    client = MCPFileClient()

    await client.connect()

    # result = await client.call_tool
    # (
    #     "save_document",
    #     {
    #         "file_path": "Demo Directory/readme.txt",
    #         "content": "Hello MCP"
    #     }
    # )
    result = await client.call_tool(
    "delete_file",
    {
        "file_path": "Demo Directory/README.md"
    }
    )

    print(result)

    await client.close()


if __name__ == "__main__":
    asyncio.run(main())