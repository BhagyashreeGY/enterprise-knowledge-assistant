
from pathlib import Path
from langchain_community.vectorstores import FAISS

from embeddings import get_embedding_model
from document_loader import load_and_split_documents


BASE_DIR = Path(__file__).resolve().parent.parent
FAISS_INDEX_DIR = BASE_DIR / "faiss_index"


def create_vector_store():
    chunks = load_and_split_documents()
    embedding_model = get_embedding_model()

    vector_store = FAISS.from_texts(
        texts=chunks,
        embedding=embedding_model
    )

    return vector_store


def save_vector_store():
    vector_store = create_vector_store()

    vector_store.save_local(str(FAISS_INDEX_DIR))

    print("\nFAISS database saved successfully!")


def load_vector_store():
    embedding_model = get_embedding_model()

    if not FAISS_INDEX_DIR.exists():
        raise FileNotFoundError(
            "FAISS database not found. Please create it first."
        )

    vector_store = FAISS.load_local(
        str(FAISS_INDEX_DIR),
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return vector_store


def search_documents(question):
    vector_store = load_vector_store()

    results = vector_store.similarity_search(
        query=question,
        k=3
    )

    return results


if __name__ == "__main__":
    save_vector_store()
