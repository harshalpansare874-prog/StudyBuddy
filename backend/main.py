from backend.rag import process_document, answer_question
from fastapi import FastAPI, File, UploadFile, HTTPException
import uuid
from pydantic import BaseModel
from backend.database import create_tables, insert_document, insert_chunks, get_chunks

class QuestionRequest(BaseModel):
    document_id: str
    query: str

app = FastAPI()
app.state.vector_stores = {}
create_tables()

@app.get("/")
async def home():
    return {"message": "Welcome to StudyBuddy AI!"}

@app.post("/ask")
async def ask_question(request: QuestionRequest):
    document_id = request.document_id
    query = request.query

    if document_id not in app.state.vector_stores:
        raise HTTPException(
            status_code= 404,
            detail= "Document not found"
        )

    vector_store = app.state.vector_stores[document_id]

    chunks = get_chunks(document_id)
    answer = answer_question(query, vector_store, chunks)

    return {"document_id": document_id,
            "query": query,
            "answer": answer}

@app.post("/upload")
async def create_upload_file(file: UploadFile):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code= 400,
            detail= "File extension not allowed"
        )

    contents = await file.read()
    document_id = str(uuid.uuid4())

    try:
        chunked_text, vector_store = process_document(contents)
    except ValueError as error:
        raise HTTPException(
            status_code= 400,
            detail= str(error)
        )

    app.state.vector_stores[document_id] = vector_store
    unique_pages = {chunk["page"] for chunk in chunked_text}

    insert_document(document_id,
                    file_name=file.filename,
                    file_size=len(contents),
                    total_pages=len(unique_pages),
                    total_chunks=len(chunked_text) )

    insert_chunks(document_id, chunked_text)

    return {"document_id": document_id ,
            "file_size": len(contents),
            "file_name": file.filename,
            "file_content_type": file.content_type,
            "pages": len(unique_pages),
            "total_chunks": len(chunked_text),
            "chunks": chunked_text
            }




