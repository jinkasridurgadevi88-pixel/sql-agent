
import streamlit as st

from sql_agent.sql_generator import generate_sql
from sql_agent.query_executor import execute_query


# Page configuration
st.set_page_config(
    page_title="SQL Agent",
    page_icon="🤖",
    layout="wide"
)


# Sidebar
st.sidebar.title("🤖 SQL Agent")

st.sidebar.write("SQL Assistant")

st.sidebar.divider()

st.sidebar.subheader("Project Information")

st.sidebar.write("• Python")
st.sidebar.write("• MySQL")
st.sidebar.write("• SQLAlchemy")
st.sidebar.write("• Pandas")
st.sidebar.write("• Streamlit")

st.sidebar.divider()

st.sidebar.caption("Built with Python, MySQL and Streamlit.")


# Application title
st.title("🤖 SQL Agent")

st.write(
    "An interactive SQL assistant that converts natural-language "
    "questions into SQL queries, retrieves database results, "
    "and displays them in an easy-to-understand format."
)

st.subheader("Example Questions")

st.write("Try asking questions like:")

st.write("• Show all sales")
st.write("• What are the products?")
st.write("• What are the total sales?")
st.write("• Show electronics sales")

# User input
user_question = st.text_input(
    "Enter your question:"
)


# Generate SQL button
if st.button("Generate SQL"):

    if user_question.strip():

        with st.spinner("Generating SQL query..."):

            sql_query = generate_sql(user_question)

        if sql_query is None:

            st.warning(
                "Sorry, I couldn't understand your question. "
                "Please try asking about sales, products, "
                "total sales, or electronics."
            )

        else:

            st.subheader("Generated SQL")

            st.code(sql_query, language="sql")

            with st.spinner("Executing database query..."):

                results = execute_query(sql_query)

            if results is not None:

                st.subheader("Query Results")

                st.dataframe(
                    results,
                    width="stretch"
                )

            else:
                st.error("Unable to execute the SQL query.")

    else:
        st.warning("Please enter a question.")
