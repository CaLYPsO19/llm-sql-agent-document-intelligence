import streamlit as st
import requests
import pandas as pd
from app.common import ask_sql

API_URL = "http://127.0.0.1:8000/users"

st.title("What's on your mind today?")

question = st.text_area(
    "Question:",
    height=100,   
    placeholder="Type your question here..."
)

if question:
    st.session_state["latest_query"] = question
    response_query = ask_sql(question)
    print("Response:------", response_query)

if st.button("Load Data"):
    response = requests.post(
        API_URL,
        json={"query": response_query}
    )

    data = response.json()

    if data["status"] == "success":
        df = pd.DataFrame(data["data"])
        st.success(f"{data['count']} records loaded")
        st.dataframe(df, use_container_width=True)
    else:
        st.error(data["message"])


