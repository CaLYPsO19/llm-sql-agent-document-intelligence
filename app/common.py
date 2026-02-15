import re
import os
import pymysql
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from langchain.agents import load_tools
from langchain_openai import ChatOpenAI
# from langchain.prompts import PromptTemplate
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents.agent_toolkits.sql.base import create_sql_agent
# from app.table_desc import schema
from app.schemas import FULL_SCHEMA as schema

load_dotenv()

# print("Schemas-------->" ,schema)

# Prompt 
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(model="gpt-4o", temperature=0.1)
prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are an expert SQL assistant.
    - Generate only MySQL queries.
    - Do NOT hallucinate columns or tables beyond schema provided.
    - Do NOT explain, return ONLY SQL.
    - If the user is asking for non-SQL info, say: "I can only generate SQL based on the provided schema."
    Here is the table schema:
    {schema}
     You have access to these schemas: in {schema}. Use the appropriate schema to generate the SQL query.
    """),
    ("human", "{question}")
])
chain = prompt | llm

# Extract SQL
def extract_sql(text):
    match = re.search(r"```sql\s*(.*?)```", text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return text.strip()

# LIMIT clause
# def add_limit_clause(query, limit=10):
#     """Add LIMIT clause if not present."""
#     q = query.strip().rstrip(";") 
#     if re.search(r"\blimit\b", q, re.IGNORECASE):
#         return q + ";"
#     return f"{q} LIMIT {limit};"

# SQL generation
def ask_sql(question, limit=10):
    res = chain.invoke({"schema": schema, "question": question})
    query = extract_sql(res.content)
    print("Generated SQL Query:---------------->")
    print(query)

    try:
        print("Inside try ---------------->")
        # limited_result = db.run(limited_query)
        # count_query = f"SELECT COUNT(*) AS total_rows FROM ({query.rstrip(';')}) AS subq;"
        # total_result = db.run(count_query)
        # print("Total Rows:", total_result)

        # if limited_result:
        #     print("Query Result (showing max 10 rows):", limited_result)
        #     formatted = llm.invoke(
        #         f"""
        #         Convert the following database rows into a clean, aligned text table.
        #         Do NOT add explanations. Only return the table.
        #         Rows:
        #         {limited_result}
        #         """
        #     )
        #     print("\nFormatted Output:\n")
        #     print(formatted.content)
        # else:
        #     print("\nQuery executed but returned no rows.")

    except Exception as e:
        print("\nError executing query:", e)
    return query

