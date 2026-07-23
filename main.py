"""Defines the Golden Quill API and its endpoints."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from database_document_manager import DatabaseDocumentManager


app = FastAPI()
manager = DatabaseDocumentManager()


class DocumentCreate(BaseModel):
    """Input needed to create a document."""

    title: str
    content: str


@app.get("/health")
def health() -> dict[str, str]:
    """Return whether the API is running."""

    return {"status": "ok"}


@app.post("/documents", status_code=201)
def create_document(document: DocumentCreate) -> dict:
    """Create and return a document."""

    try:
        return manager.add_document(
            title=document.title,
            content=document.content,
        )
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error


@app.get("/documents")
def list_documents() -> list[dict]:
    """Return all documents."""

    return manager.list_documents()


@app.get("/documents/search")
def search_documents(keyword: str) -> list[dict]:
    """Return documents containing the keyword."""

    return manager.search_documents(keyword)


@app.get("/documents/{document_id}")
def get_document(document_id: int) -> dict:
    """Return one document."""

    document = manager.get_document(document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

    return document


@app.delete("/documents/{document_id}", status_code=204)
def delete_document(document_id: int) -> None:
    """Delete one document."""

    deleted = manager.delete_document(document_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )


