import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


def get_llm():

    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found.")

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key
    )

    return llm
def ask_llm(question):

    llm = get_llm()

    response = llm.invoke(question)

    return response.content[0]["text"]
if __name__ == "__main__":

    answer = ask_llm("What is cloud computing?")

    print("Gemini's Answer:")
    print(answer)