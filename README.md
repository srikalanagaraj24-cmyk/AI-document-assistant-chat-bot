# AI Document Assistant – RAG Based PDF Chatbot

## Project Overview
AI Document Assistant is a Retrieval-Augmented Generation (RAG) based application that allows users to upload PDF documents and ask questions based on their content.

The application retrieves relevant information from uploaded documents and uses Google's Gemini LLM to generate context-based answers.

It is designed to provide answers from the uploaded documents and avoid generating unsupported information.

## Features
- Upload PDF documents through REST API.
- Extract text from PDF files.
- Split extracted text into smaller chunks.
- Generate embeddings using Hugging Face BGE.
- Store document embeddings in ChromaDB.
- Retrieve relevant information using semantic search.
- Generate answers using Google Gemini.
- REST API testing through FastAPI Swagger UI.

## Technologies Used
- Python 3.13
- FastAPI
- LangChain
- Google Gemini API
- Hugging Face – BAAI/bge-small-en-v1.5
- ChromaDB
- PyPDF
- Uvicorn

## Project Architecture

PDF Upload → Text Extraction → Text Chunking → Embeddings → ChromaDB → Semantic Retrieval → Gemini LLM → Answer

## Project Structure

```text
ai_assistant_chatbot/
│
├── main.py
├── doc_index.py
├── pdf_processor.py
├── text_chunker.py
├── embedding.py
├── vector_db.py
├── retriever.py
├── llm.py
├── requirements.txt
├── .env
├── .gitignore
├── documents/
└── vectorstore/
```

## Installation

1. Clone the repository.

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the environment:

```bash
source venv/Scripts/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

## Run the Application

```bash
uvicorn main:app --reload
```

Open Swagger UI:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/upload` | Upload and index a PDF |
| POST | `/ask` | Ask questions about uploaded documents |

## Example Question Request

```json
{
  "question": "What is Retrieval-Augmented Generation?"
}
```

## Future Improvements
- Support for multiple document management.
- Document-specific question answering.
- Improved retrieval accuracy.
- Conversation history.

## Author
Developed as a Generative AI project using Python, LangChain, Hugging Face, ChromaDB and Google Gemini.