
from langchain_chroma import Chroma
from embedding import embeddings



vector_db = Chroma(
    persist_directory="vectorstore",
    embedding_function=embeddings,
    collection_name="document_collection"
)


def search_document(question):

    results = vector_db.similarity_search(
        question,
        k=3
    )

    return results


if __name__ == "__main__":

    question = input("Ask a question about your PDF: ")

    results = search_document(question)

    print("\nRelevant Information:\n")

    for i, result in enumerate(results):

        print(f"Result {i + 1}:")
        print(result.page_content)
        print("-" * 50)
