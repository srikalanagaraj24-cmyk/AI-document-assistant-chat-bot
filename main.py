
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from pathlib import Path

from llm import generate_answer
from doc_index import index_pdf


app = FastAPI(
    title="AI Document Assistant",
    description="Upload PDFs and ask questions using RAG",
    version="1.0"
)

DOCUMENT_FOLDER = Path("documents")
DOCUMENT_FOLDER.mkdir(exist_ok=True)



class QuestionRequest(BaseModel):
    question: str



@app.get("/")
def home():

    return {
        "message": "AI Document Assistant API is running!"
    }



@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_path = DOCUMENT_FOLDER / Path(file.filename).name

    content = await file.read()

    if not content.startswith(b"%PDF"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    file_path.write_bytes(content)

    
    try:
        total_chunks = index_pdf(file_path)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"PDF indexing failed: {str(e)}"
        )

    return {
        "message": "PDF uploaded and indexed successfully!",
        "filename": file.filename,
        "total_chunks": total_chunks
    }



@app.post("/ask")
def ask_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:

        answer = generate_answer(request.question)

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
