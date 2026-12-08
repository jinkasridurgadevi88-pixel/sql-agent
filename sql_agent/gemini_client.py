from sql_agent.config import AI_PROVIDER


def get_ai_response(prompt):
    """
    Generate a SQL response using the selected provider.
    """

    if AI_PROVIDER == "mock":

        question = prompt.lower()

        if "all sales" in question or "show sales" in question:
            return "SELECT * FROM sales"

        elif "total sales" in question:
            return (
                "SELECT SUM(quantity * price) "
                "AS total_sales FROM sales"
            )

        elif "products" in question:
            return "SELECT product_name FROM sales"

        elif "electronics" in question:
            return (
                "SELECT * FROM sales "
                "WHERE category = 'Electronics'"
            )

        else:
            return None

    else:
        raise ValueError("Unsupported AI provider.")
