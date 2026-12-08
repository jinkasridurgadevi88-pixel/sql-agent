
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

st.sidebar.write("AI-Powered SQL Assistant")

st.sidebar.divider()

st.sidebar.subheader("Project Information")

st.sidebar.write("• Python")
st.sidebar.write("• MySQL")
st.sidebar.write("• SQLAlchemy")
st.sidebar.write("• Pandas")
st.sidebar.write("• Streamlit")

st.sidebar.divider()

st.sidebar.caption("Developed as a Python portfolio project.")


# Application title
st.title("🤖 AI-Powered SQL Agent")

st.write(
    "Ask questions about your database using natural language."
)


# User input
user_question = st.text_input(
    "Enter your question:"
)


# Generate SQL button
if st.button("Generate SQL"):

    if user_question:

        with st.spinner("Generating SQL query..."):

            sql_query = generate_sql(user_question)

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

