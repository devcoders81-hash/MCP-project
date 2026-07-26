import re


ALLOWED_KEYWORDS = {
    "SELECT",
    "WITH",
    "EXPLAIN"
}


FORBIDDEN_KEYWORDS = {
    "INSERT",
    "UPDATE",
    "DELETE",
    "DROP",
    "TRUNCATE",
    "ALTER",
    "CREATE",
    "REPLACE",
    "GRANT",
    "REVOKE",
    "MERGE",
    "CALL",
    "EXEC",
    "EXECUTE"
}


def validate_sql(sql: str) -> bool:
    """
    Validate SQL before execution.
    Allows only read-only queries.
    """

    if not sql or not sql.strip():
        raise ValueError("SQL query cannot be empty.")

    sql = sql.strip()

    # Remove trailing semicolon
    if sql.endswith(";"):
        sql = sql[:-1]

    sql_upper = sql.upper()

    # Block multiple statements
    if ";" in sql_upper:
        raise ValueError("Multiple SQL statements are not allowed.")

    # Extract first keyword
    match = re.match(r"^\s*(\w+)", sql_upper)

    if not match:
        raise ValueError("Invalid SQL.")

    first_keyword = match.group(1)

    if first_keyword not in ALLOWED_KEYWORDS:
        raise ValueError(
            f"Only SELECT queries are allowed. Found '{first_keyword}'."
        )

    # Check forbidden keywords
    for keyword in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{keyword}\b", sql_upper):
            raise ValueError(
                f"Forbidden SQL keyword detected: {keyword}"
            )

    return True