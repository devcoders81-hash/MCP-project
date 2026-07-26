from sqlalchemy import inspect
from db.database import engine


def get_database_schema():

    inspector = inspect(engine)

    schema = {}

    tables = inspector.get_table_names()

    for table in tables:

        columns = inspector.get_columns(table)

        schema[table] = []

        for column in columns:

            schema[table].append({
                "name": column["name"],
                "type": str(column["type"])
            })

    return schema