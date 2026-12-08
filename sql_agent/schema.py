from sqlalchemy import inspect
from sql_agent.database import engine


def get_database_schema():
    """
    Automatically read database tables and columns.
    """

    inspector = inspect(engine)

    schema = {}

    tables = inspector.get_table_names()

    for table in tables:
        columns = inspector.get_columns(table)

        schema[table] = []

        for column in columns:
            column_info = (
                f"{column['name']} ({column['type']})"
            )

            schema[table].append(column_info)

    return schema