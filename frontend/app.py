import streamlit as st
import requests

st.title("🧘 Ask Me Anything About Yoga")

query = st.text_input("Ask your question")

if st.button("Ask"):
    res = requests.post(
        "http://localhost:8000/ask",
        params={"query": query}
    )
    st.write(res.json()["answer"])
