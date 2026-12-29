
from vector_store import search_documents
from llm import get_llm


def answer_question(question):
    # Step 1: Retrieve relevant documents from saved FAISS database
    results = search_documents(question)

    # Step 2: Collect retrieved information
    context = "\n\n".join(
        document.page_content for document in results
    )

    # Step 3: Prepare the prompt
    prompt = f"""
You are an AI assistant for Vaayu Infra Solutions.

Answer the question using ONLY the information
provided in the context below.

If the answer is not available in the context,
clearly say that you do not have that information.

Context:
{context}

Question:
{question}

Answer:
"""

    # Step 4: Generate answer using Gemini
    llm = get_llm()
    response = llm.invoke(prompt)

    # Step 5: Extract clean text from Gemini response
    answer = response.content

    if isinstance(answer, list):
        answer = "\n".join(
            block["text"]
            for block in answer
            if isinstance(block, dict) and "text" in block
        )

    return answer



from vector_store import search_documents
from llm import get_llm


def answer_question(question):
    results = search_documents(question)

    context = "\n\n".join(
        document.page_content for document in results
    )

    prompt = f"""
You are an AI assistant for Vaayu Infra Solutions.

Answer the question using ONLY the information
provided in the context below.

If the answer is not available in the context,
clearly say that you do not have that information.

Context:
{context}

Question:
{question}

Answer:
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

    return answer


if __name__ == "__main__":

    questions = [
        "How many annual leaves can employees take?",
        "How should employees report suspicious emails?",
        "How can employees reset their forgotten passwords?",
        "What is the company's maternity leave policy?"
    ]

    for question in questions:
        print("\n" + "=" * 60)
        print("Question:", question)

        answer = answer_question(question)

        print("\nAI Assistant:", answer)
