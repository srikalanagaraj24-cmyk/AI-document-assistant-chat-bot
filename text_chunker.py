
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pdf_processor import extract_text


def split_text(text):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = text_splitter.split_text(text)

    return chunks


if __name__ == "__main__":

    pdf_path = "documents/sample_ai_research_document.pdf"

    extracted_text = extract_text(pdf_path)

    chunks = split_text(extracted_text)

    print("\nTotal Chunks:", len(chunks))

    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i + 1}:")
        print(chunk)
        print("-" * 50)
