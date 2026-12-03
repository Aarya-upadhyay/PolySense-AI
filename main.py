
from retrieval.search import search_policy
from generation.answer_generator import generate_answer


def ask_policy_question(question):
    results = search_policy(question, n_results=2)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    if not documents:
        return "No relevant policy information was found.", []

    context_parts = []
    citations = []

    for document, metadata in zip(documents, metadatas):
        source = metadata["source"]
        page_number = metadata["page_number"]

        context_parts.append(
            f"Source: {source}\n"
            f"Page: {page_number}\n"
            f"Content: {document}"
        )

        citation = {
            "source": source,
            "page": page_number
        }

        if citation not in citations:
            citations.append(citation)

    context = "\n\n".join(context_parts)

    answer = generate_answer(question, context)

    return answer, citations
