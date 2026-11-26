
from langchain_huggingface import HuggingFaceEmbeddings
from text_chunker import split_text
from pdf_processor import extract_text



embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True},
    
)


if __name__ == "__main__":

    pdf_path = "documents/sample_ai_research_document.pdf"

    text = extract_text(pdf_path)

   
    chunks = split_text(text)

   
    vectors = embeddings.embed_documents(chunks)

    print("Total Chunks:", len(chunks))
    print("Total Embeddings:", len(vectors))
    print("Vector Dimensions:", len(vectors[0]))

    print("\nFirst Chunk:")
    print(chunks[0])

    print("\nFirst Vector (first 5 values):")
    print(vectors[0][:5])
