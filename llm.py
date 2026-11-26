
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from retriever import search_document
import os

load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0
)


def generate_answer(question):

    
    results = search_document(question)

    
    context = "\n\n".join(
        result.page_content for result in results
    )

    
    prompt = f"""
    You are an AI Document Assistant.

    Answer the question using ONLY the information
    available in the document context below.

    If the answer is not available in the context,
    clearly say:
    "The answer is not available in the uploaded document."

    Document Context:
    {context}

    User Question:
    {question}

    Answer:
    """

    response = llm.invoke(prompt)

    answer = ""

    for block in response.content:
        if block.get("type") == "text":
            answer += block.get("text", "")

    return answer


if __name__ == "__main__":

    question = input("Ask a question about your PDF: ")

    answer = generate_answer(question)

    print("\nAI Generated Answer:\n")
    print(answer)
