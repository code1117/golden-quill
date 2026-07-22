"""Defines Golden Quill's FastAPI application and API endpoints."""

from fastapi import FastAPI
from pydantic import BaseModel

from document_manager import DocumentManager


app = FastAPI()
manager = DocumentManager()


class DocumentCreate(BaseModel):
    """Input required to create a document."""

    title: str
    content: str 




@app.get("/health")
def health() -> dict[str, str]:
    """Return whether the API is running."""

    return {"status": "ok"}


@app.post("/documents")
def create_document(document: DocumentCreate) -> dict:
    """Create and return a new document."""

    return manager.add_document(
        title=document.title,
        content=document.content,
    )


