from langchain_huggingface import HuggingFaceEmbeddings
from document_loader import load_and_split_documents
def get_embedding_model():
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embedding_model
if __name__ == "__main__":
    model = get_embedding_model()

    chunks = load_and_split_documents()

    print("Total chunks loaded:", len(chunks))

    vectors = model.embed_documents(chunks)

    print("Embeddings generated successfully!")
    print("Total embeddings:", len(vectors))
    print("Dimensions per embedding:", len(vectors[0]))