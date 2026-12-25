
import os
import uuid
import tempfile

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from cleaning import clean_text
from embeddings import generate_embeddings, generate_query_embedding
from vector_store import store_chunks, search_chunks
from llm import generate_answer


app = FastAPI(title="DocuMind RAG API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "DocuMind API is running!"}


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:
            temp_file.write(content)
            temp_path = temp_file.name

        loader = PyPDFLoader(temp_path)
        documents = loader.load()

        if not documents:
            raise HTTPException(
                status_code=400,
                detail="No readable pages found in PDF."
            )

        for doc in documents:
            doc.page_content = clean_text(doc.page_content)
            doc.metadata["source"] = file.filename

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

        chunks = text_splitter.split_documents(documents)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No text could be extracted from this PDF."
            )

        embeddings = generate_embeddings(chunks)

        document_id = str(uuid.uuid4())

        store_chunks(
            chunks,
            embeddings,
            document_id=document_id
        )

        return {
            "message": "Document uploaded and processed successfully!",
            "filename": file.filename,
            "pages": len(documents),
            "chunks": len(chunks),
            "document_id": document_id
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    results = search_chunks(
        generate_query_embedding(question),
        n_results=5
    )

    retrieved_chunks = results["documents"][0]

    if not retrieved_chunks:
        raise HTTPException(
            status_code=404,
            detail="No relevant documents found. Upload a PDF first."
        )

    context = "\n\n".join(retrieved_chunks)

    answer = generate_answer(question, context)

    metadata = results["metadatas"][0]
    distances = results["distances"][0]

    sources = []

    for meta, distance in zip(metadata, distances):
        sources.append({
            "filename": meta.get("source", "Unknown"),
            "page": meta.get("page", 0) + 1,
            "distance": round(distance, 4)
        })

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }
