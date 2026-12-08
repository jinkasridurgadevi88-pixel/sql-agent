
import re
import pandas as pd
from sqlalchemy import text
from sql_agent.database import engine


MAX_ROWS = 100


def is_safe_sql(sql_query):
    """
    Allow only read-only SELECT queries.
    """

    if not isinstance(sql_query, str) or not sql_query.strip():
        return False

    # Remove SQL comments
    cleaned_query = re.sub(
        r"/\*.*?\*/|--[^\r\n]*|#[^\r\n]*",
        " ",
        sql_query,
        flags=re.DOTALL
    ).strip()

    # Remove an optional trailing semicolon
    cleaned_query = cleaned_query.rstrip(";").strip()

    # Allow only SELECT statements
    if not re.match(r"^SELECT\b", cleaned_query, re.IGNORECASE):
        return False

    # Reject multiple statements
    if ";" in cleaned_query:
        return False

    # Reject potentially unsafe SQL operations
    forbidden = (
        r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|TRUNCATE|"
        r"REPLACE|GRANT|REVOKE|CALL|LOAD_FILE)\b|"
        r"\bINTO\s+(OUTFILE|DUMPFILE)\b|"
        r"\bFOR\s+UPDATE\b|"
        r"\bLOCK\s+IN\s+SHARE\s+MODE\b"
    )

    if re.search(forbidden, cleaned_query, re.IGNORECASE):
        return False

    return True


def execute_query(sql_query):
    """
    Validate SQL, execute it and return a Pandas DataFrame.
    """

    if not is_safe_sql(sql_query):
        print("Unsafe SQL query rejected.")
        return None

    try:
        # Remove trailing semicolon
        cleaned_query = sql_query.strip().rstrip(";").strip()

        # Add a row limit if one is not already present
        if not re.search(r"\bLIMIT\b", cleaned_query, re.IGNORECASE):
            cleaned_query += f" LIMIT {MAX_ROWS}"

        with engine.connect() as connection:
            result = pd.read_sql(
                text(cleaned_query),
                connection
            )

        return result

    except Exception as e:
        print("Query execution failed:", e)
        return None
