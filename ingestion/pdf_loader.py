
from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    reader = PdfReader(str(path))
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append({
                "page_number": page_number,
                "text": text.strip(),
                "source": path.name
            })

    return documents


def load_multiple_pdfs(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    pdf_files = list(folder.glob("*.pdf"))
    all_documents = []

    for pdf_file in pdf_files:
        pages = load_pdf(pdf_file)

        for page in pages:
            all_documents.append(page)

    return all_documents


if __name__ == "__main__":
    folder = "data/uploaded_policies"

    pages = load_multiple_pdfs(folder)

    print("PDF loading completed!")
    print("Total pages extracted:", len(pages))

    for page in pages:
        print(f"\nSource: {page['source']}")
        print(f"Page: {page['page_number']}")
        print(page["text"][:200])
