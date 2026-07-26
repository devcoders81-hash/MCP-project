from mcp.server.fastmcp import FastMCP

from services.database_assistant import ask_database
from tools.schema_tool import get_database_schema
from tools.execute_sql import execute_query


mcp = FastMCP("Database AI Assistant")


@mcp.tool()
def query_database(question: str):
    return ask_database(question)


@mcp.tool()
def database_schema():
    return get_database_schema()


@mcp.tool()
def execute_sql(sql: str):
    return execute_query(sql)


if __name__ == "__main__":
    mcp.run()