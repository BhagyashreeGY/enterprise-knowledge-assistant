
from vector_store import search_documents
from llm import get_llm


def rewrite_question(question, chat_history):
    """
    Converts a follow-up question into a standalone question
    using previous conversation history.
    """

    if not chat_history:
        return question

    history_text = ""

    for message in chat_history:
        history_text += (
            f"{message['role']}: {message['content']}\n"
        )

    prompt = f"""
You are a question rewriting assistant.

Your task is to rewrite the user's latest question
as a standalone question using the conversation history.

Conversation History:
{history_text}

Latest Question:
{question}

Instructions:
1. Understand what the user is referring to.
2. Include the necessary context from previous messages.
3. Do not answer the question.
4. Do not add information that is not in the conversation.
5. Return only the rewritten question.

Rewritten Question:
"""

    llm = get_llm()
    response = llm.invoke(prompt)

    answer = response.content

    if isinstance(answer, list):
        answer = "\n".join(
            block["text"]
            for block in answer
            if isinstance(block, dict) and "text" in block
        )

    return answer.strip()


def answer_question(question, chat_history=None):

    if chat_history is None:
        chat_history = []

    # Step 1: Rewrite the question using conversation history
    standalone_question = rewrite_question(
        question,
        chat_history
    )

    print("\nRewritten Question:", standalone_question)

    # Step 2: Retrieve documents using the rewritten question
    results = search_documents(standalone_question)

    context = "\n\n".join(
        document.page_content for document in results
    )

    # Step 3: Create the final prompt
    prompt = f"""
You are an Enterprise Knowledge Assistant.

Previous Conversation:
{chat_history}

Retrieved Document Context:
{context}

Current Question:
{question}

Instructions:
1. Answer using only the retrieved document context.
2. Use conversation history to understand the question.
3. If the answer is unavailable in the context,
   clearly say that it is not available in the provided documents.
4. Do not invent company policies.
5. Give clear and simple answers.

Answer:
"""

    # Step 4: Generate the final answer
    llm = get_llm()
    response = llm.invoke(prompt)

    answer = response.content

    if isinstance(answer, list):
        answer = "\n".join(
            block["text"]
            for block in answer
            if isinstance(block, dict) and "text" in block
        )

    return answer


if __name__ == "__main__":

    history = []

    questions = [
        "How many annual leaves do employees get?",
        "What if I need more?"
    ]

    for question in questions:

        print("\nQuestion:", question)

        answer = answer_question(question, history)

        print("\nAI Assistant:", answer)

        history.append({
            "role": "user",
            "content": question
        })

        history.append({
            "role": "assistant",
            "content": answer
        })
