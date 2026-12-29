import os
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
def load_and_split_documents():
# Find the project root directory
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Locate the company documents folder
    DOCUMENTS_DIR = BASE_DIR / "data" / "documents"
    # Find all text files in the documents folder
    file_paths = list(DOCUMENTS_DIR.glob("*.txt"))
    all_chunks = []

    print("Files found:", len(file_paths))
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    for file_path in file_paths:
        print(file_path.name)
        # Read each company document
    for file_path in file_paths:

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

            chunks = text_splitter.split_text(content)
            all_chunks.extend(chunks)

        print("\nDocument:", file_path.name)
        print("Number of chunks:", len(chunks))

        for i, chunk in enumerate(chunks, start=1):
            print(f"\nChunk {i}:")
            print(chunk)
    print("\nTotal chunks collected:", len(all_chunks))        
    return all_chunks
if __name__ == "__main__":
    chunks = load_and_split_documents()
    print("Total chunks collected:", len(chunks))

