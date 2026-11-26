
from langchain_chroma import Chroma
from embedding import embeddings
from text_chunker import split_text
from pdf_processor import extract_text



pdf_path = "documents/sample_ai_research_document.pdf"


text = extract_text(pdf_path)


chunks = split_text(text)


vector_db = Chroma.from_texts(
    texts=chunks,
    embedding=embeddings,
    collection_name="document_collection",
    persist_directory="vectorstore"
)

print("PDF content stored in ChromaDB successfully!")

print("Total stored chunks:", vector_db._collection.count())
