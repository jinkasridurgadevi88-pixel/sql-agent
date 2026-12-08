
from sql_agent.gemini_client import get_ai_response
from sql_agent.schema import get_database_schema


def generate_sql(user_question):
    """
    Convert a user's question into an SQL query.
    """

    database_schema = get_database_schema()

    prompt = (
        "Convert the following question into a MySQL SELECT query. "
        "Use only the tables and columns provided in the schema. "
        "Return only the SQL query without explanation.\n\n"
        f"Database Schema: {database_schema}\n\n"
        f"User Question: {user_question}"
    )

    sql_query = get_ai_response(prompt)

    return sql_query

