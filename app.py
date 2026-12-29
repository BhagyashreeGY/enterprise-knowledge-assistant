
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
    "Ask questions about HR, IT support, security and company policies."
)

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Accept a new question
question = st.chat_input("Ask your question here...")

if question:

    # Display and store user question
    st.chat_message("user").write(question)

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    # Generate and display answer
    with st.chat_message("assistant"):
        with st.spinner("Searching documents and generating answer..."):
            answer = answer_question(question)

        st.write(answer)

    # Store assistant answer
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

