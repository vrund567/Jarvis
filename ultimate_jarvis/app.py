import streamlit as st
from brain import ask_ai

st.title("🤖 Ultimate Jarvis AI")

query = st.text_input("Ask Jarvis")

if query:
    response = ask_ai(query)
    st.write(response)