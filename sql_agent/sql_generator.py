
from sql_agent.gemini_client import get_ai_response


def generate_sql(user_question):
    """
    Convert a user's question into an SQL query.
    """
    prompt = (
        "Convert the following question into a MySQL SELECT query. "
        "Return only the SQL query without explanation.\n\n"
        f"User Question: {user_question}"
    )

    sql_query = get_ai_response(prompt)

    return sql_query
