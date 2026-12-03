
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from ingestion.pdf_loader import load_pdf


def split_text(text, chunk_size=300, chunk_overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        if end < len(text):
            space_position = text.rfind(" ", start, end)

            if space_position > start:
                end = space_position

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - chunk_overlap

    return chunks


def create_chunks(pages):
    chunks = []

    for page in pages:
        page_chunks = split_text(page["text"])

        for chunk_index, chunk_text in enumerate(page_chunks):
            chunks.append({
                "source": page["source"],
                "page_number": page["page_number"],
                "chunk_index": chunk_index,
                "text": chunk_text
            })

    return chunks


if __name__ == "__main__":
    pages = load_pdf("data/sample_policies/sample_policy.pdf")
    chunks = create_chunks(pages)

    print("Chunking completed successfully!")
    print("Total chunks:", len(chunks))

    for chunk in chunks:
        print(f"\nSource: {chunk['source']}")
        print(f"Page: {chunk['page_number']}")
        print(f"Chunk: {chunk['chunk_index'] + 1}")
        print(chunk["text"])
