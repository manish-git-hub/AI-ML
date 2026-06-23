from fastapi import FastAPI
from pydantic import BaseModel

from rag import get_answer

app = FastAPI(
    title="PDF RAG API",
    description="Question Answering API using Mistral + ChromaDB",
    version="1.0"
)


class QueryRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "PDF RAG API Running"
    }


@app.post("/ask")
def ask_question(request: QueryRequest):

    answer = get_answer(
        request.question
    )

    return {
        "question": request.question,
        "answer": answer
    }

# Made with Bob
