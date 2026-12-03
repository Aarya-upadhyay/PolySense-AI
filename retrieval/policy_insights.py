
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from retrieval.vector_store import collection


def get_policy_context(source):

    results = collection.get(
        where={"source": source},
        include=["documents", "metadatas"]
    )

    documents = results["documents"]
    metadatas = results["metadatas"]

    context_parts = []

    for document, metadata in zip(documents, metadatas):

        page = metadata["page_number"]

        context_parts.append(
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {document}"
        )

    return "\n\n".join(context_parts)


def get_available_policies():

    results = collection.get(
        include=["metadatas"]
    )

    policy_names = set()

    for metadata in results["metadatas"]:
        policy_names.add(metadata["source"])

    return sorted(policy_names)




if __name__ == "__main__":

    policies = get_available_policies()

    print("Available Policies:")

    for policy in policies:
        print("-", policy)

    if policies:
        context = get_policy_context(policies[0])

        print("\nPolicy Context:\n")
        print(context)
