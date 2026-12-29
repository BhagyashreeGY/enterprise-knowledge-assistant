
import sys
from pathlib import Path
import streamlit as st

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

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Accept new question
question = st.chat_input("Ask your question here...")

if question:

    # Display user question
    st.chat_message("user").write(question)

    # Store user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Get previous conversation, excluding current question
    chat_history = st.session_state.messages[:-1]

    # Generate contextual answer
    with st.chat_message("assistant"):

        with st.spinner("Thinking and searching documents..."):

            answer = answer_question(
                question,
                chat_history
            )

        st.write(answer)

    # Store assistant answer
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })


