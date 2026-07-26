import asyncio

from mcp import ClientSession
from mcp.client.stdio import stdio_client
from mcp import StdioServerParameters


server = StdioServerParameters(
    command="python",
    args=["mcp_server.py"]
)


async def main():

    async with stdio_client(server) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.call_tool(
                "query_database",
                {
                    "question": "Show top 5 employees by salary"
                }
            )

            print(result)


asyncio.run(main())