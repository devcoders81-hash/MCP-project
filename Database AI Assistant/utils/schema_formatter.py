class SchemaFormatter:
    def __init__(self):
        pass
    def schema_to_string(self,schema: dict):

        output = ""

        for table, columns in schema.items():

            output += f"\nTable: {table}\n"

            for column in columns:
                output += (
                    f"- {column['name']} "
                    f"({column['type']})\n"
                )

        return output