from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from db.database import engine
from utils.validator import validate_sql


def execute_query(sql: str):
    """
    Execute a validated SQL query and return the results.
    """

    validate_sql(sql)

    try:

        with engine.connect() as connection:

            result = connection.execute(text(sql))

            rows = result.fetchall()

            columns = result.keys()

            data = [
                dict(zip(columns, row))
                for row in rows
            ]

            return {
                "success": True,
                "row_count": len(data),
                "columns": list(columns),
                "data": data
            }

    except SQLAlchemyError as e:

        return {
            "success": False,
            "error": str(e)
        }