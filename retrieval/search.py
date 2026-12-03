
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from embeddings.embedder import generate_embedding
from retrieval.vector_store import collection


def search_policy(query, n_results=2):
    query_embedding = generate_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    return results


if __name__ == "__main__":
    question = "What is the waiting period for pre-existing diseases?"

    results = search_policy(question)

    print("\nUser Question:", question)
    print("\nRelevant Policy Information:\n")

    for i, document in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][i]

        print(f"Result {i + 1}")
        print("Source:", metadata["source"])
        print("Page:", metadata["page_number"])
        print("Content:", document)
        print("-" * 50)
