
import sys
from pathlib import Path

# Add project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import chromadb

from embeddings.embedder import generate_embedding
from ingestion.pdf_loader import load_pdf
from ingestion.chunker import create_chunks




# Create a persistent ChromaDB client
client = chromadb.PersistentClient(path="chroma_db")


# Create or access our collection
collection = client.get_or_create_collection(
    name="policy_documents"
)


def store_chunks(chunks):

    for chunk in chunks:

        embedding = generate_embedding(chunk["text"])

        collection.upsert(
            ids=[f"{Path(chunk['source']).stem}_page_{chunk['page_number']}_chunk_{chunk['chunk_index']}"],
            documents=[chunk["text"]],
            embeddings=[embedding],
            metadatas=[{
    "source": chunk["source"],
    "page_number": chunk["page_number"],
    "chunk_index": chunk["chunk_index"]
}]
        )

    print("Chunks stored successfully!")
    print("Total stored chunks:", collection.count())


if __name__ == "__main__":

    pages = load_pdf("data/sample_policies/sample_policy.pdf")

    chunks = create_chunks(pages)

    store_chunks(chunks)

if __name__ == "__main__":
    print("\nStored policy records:\n")

    data = collection.get(
        include=["documents", "metadatas"]
    )

    for metadata in data["metadatas"]:
        print(metadata["source"], metadata["page_number"])

    print("\nTotal records:", collection.count())
