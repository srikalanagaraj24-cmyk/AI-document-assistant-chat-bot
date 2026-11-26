
from pypdf import PdfReader
from pathlib import Path


def extract_text(pdf_path):

    reader = PdfReader(pdf_path)

    extracted_text = ""

    for page_number, page in enumerate(reader.pages):

        page_text = page.extract_text()

        if page_text:
            extracted_text += page_text + "\n"

    return extracted_text


if __name__ == "__main__":

    pdf_path = Path("documents/sample_ai_research_document.pdf")

    text = extract_text(pdf_path)

    print("\nExtracted PDF Content:\n")
    print(text)
