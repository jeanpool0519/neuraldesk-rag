"""AI RAG platform for enterprise knowledge retrieval"""
from fastapi import FastAPI

app = FastAPI(title="neuraldesk-rag", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok", "service": "neuraldesk-rag"}
