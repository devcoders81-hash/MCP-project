from tools.schema_tool import get_database_schema
from tools.execute_sql import execute_query
from services.sql_generator import generate_sql
from utils.schema_formatter import SchemaFormatter
def ask_database(question: str):

    # Step 1
    schema = get_database_schema()
    formatter = SchemaFormatter()

    # Step 2
    schema_text = formatter.schema_to_string(schema)

    # Step 3
    sql = generate_sql(
        question=question,
        schema=schema_text
    )

    # Step 4
    result = execute_query(sql)

    return {
        "success": True,
        "question": question,
        "generated_sql": sql,
        "result": result
    }