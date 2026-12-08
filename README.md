# SQL Agent – Natural Language to SQL

## Project Overview

SQL Agent is a Python-based application that allows users to ask questions about sales data using simple English.

The application converts supported questions into SQL queries, validates the queries, executes them against a MySQL database, and displays the results through a Streamlit dashboard.

The current version uses a **rule-based SQL generation approach**. It is designed as a foundation for future AI/LLM integration.

## Technologies Used

- Python
- MySQL
- SQLAlchemy
- PyMySQL
- Pandas
- Streamlit
- Python-dotenv

## Features

- Accepts natural-language questions.
- Converts supported questions into SQL queries using predefined rules.
- Validates SQL queries before execution.
- Allows read-only SELECT queries.
- Retrieves data from a MySQL database.
- Displays query results in a Streamlit dashboard.

## Project Structure

```text
sql-agent/
│
├── sql_agent/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── gemini_client.py
│   ├── query_executor.py
│   └── sql_generator.py
│
├── data/
├── .vscode/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Example Questions

Users can try questions such as:

- Show all sales
- Show total sales
- Show products
- Show electronics sales

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd sql-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows:

```bash
.venv\Scripts\activate
```

For Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file with your own MySQL database connection details.

Never upload this file to GitHub.

### 6. Set up the MySQL database

Create a database named `sql_agent_db` and a `sales` table with the columns required by the application.

Configure your database connection in `sql_agent/config.py` as needed for your environment.

### 7. Run the application

```bash
streamlit run app.py
```

## Current AI Implementation

The current version uses a mock, rule-based SQL generation provider rather than a live AI language model.

Future improvements may include integrating a language model for more flexible natural-language-to-SQL generation.

## Learning Outcomes

Through this project, I practised:

- Python application development
- MySQL database connectivity
- SQL query execution
- SQL validation
- Data handling with Pandas
- Building interactive applications with Streamlit
- Organizing a Python project into modules
- Using Git for version control

## Author

Created as a beginner Python portfolio project.
