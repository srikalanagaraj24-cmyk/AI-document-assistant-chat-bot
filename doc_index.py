
from pathlib import Path

from langchain_chroma import Chroma
from embedding import embeddings
from text_chunker import split_text
from pdf_processor import extract_text


def index_pdf(pdf_path):

    pdf_path = Path(pdf_path)

 
    text = extract_text(pdf_path)

    if not text.strip():
        raise ValueError("No readable text found in PDF")


    chunks = split_text(text)

   
    vector_db = Chroma(
        persist_directory="vectorstore",
        embedding_function=embeddings,
        collection_name="document_collection"
    )

    
    vector_db._collection.delete(
        where={"source": pdf_path.name}
    )

   
    metadata = [
        {"source": pdf_path.name, "chunk": i}
        for i in range(len(chunks))
    ]

    ids = [
        f"{pdf_path.name}_{i}"
        for i in range(len(chunks))
    ]

    vector_db.add_texts(
        texts=chunks,
        metadatas=metadata,
        ids=ids
    )

    return len(chunks)
