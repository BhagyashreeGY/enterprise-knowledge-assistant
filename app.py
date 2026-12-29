
import sys
from pathlib import Path
import streamlit as st

# Connect the src folder to our application
sys.path.insert(
    0, str(Path(__file__).resolve().parent / "src")
)

from rag_pipeline import answer_question


st.set_page_config(
    page_title="Enterprise Knowledge Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Enterprise Knowledge Assistant")

st.write(
    "Welcome to the Enterprise Knowledge Assistant."
)

st.write(
    "Ask questions about HR, IT support, security and company policies."
)

question = st.chat_input("Ask your question here...")

if question:
    st.chat_message("user").write(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching documents and generating answer..."):
            answer = answer_question(question)

        st.write(answer)
