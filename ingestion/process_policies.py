
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from ingestion.pdf_loader import load_multiple_pdfs
from ingestion.chunker import create_chunks
from retrieval.vector_store import store_chunks


def process_policies(folder_path):
    # Step 1: Load all PDFs
    pages = load_multiple_pdfs(folder_path)

    if not pages:
        print("No PDF files found in the uploaded policies folder.")
        return

    print("Total pages extracted:", len(pages))

    # Step 2: Create chunks
    chunks = create_chunks(pages)

    print("Total chunks created:", len(chunks))

    # Step 3: Store chunks in ChromaDB
    store_chunks(chunks)

    print("Policy ingestion completed successfully!")


if __name__ == "__main__":
    folder = "data/uploaded_policies"
    process_policies(folder)
