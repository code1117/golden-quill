"""Defines the Golden Quill API and its endpoints."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from database_document_manager import DatabaseDocumentManager

from rq import Retry
from rq.exceptions import DuplicateJobError, NoSuchJobError
from rq.job import Job

from background_jobs import process_document
from queue_config import document_queue, redis_connection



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


@app.post("/documents/{document_id}/process", status_code=202)
def queue_document_processing(document_id: int) -> dict:
    """Add a document-processing job to the queue."""

    if manager.get_document(document_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found",
        )

    job_id = f"process-document-{document_id}"

    try:
        job = document_queue.enqueue(
            process_document,
            document_id,
            job_id=job_id,
            unique=True,
            retry=Retry(max=2, interval=[1, 3]),
        )
    except DuplicateJobError:
        job = Job.fetch(
            job_id,
            connection=redis_connection,
        )

    return {
        "job_id": job.id,
        "status": job.get_status(refresh=True).value,
    }


@app.get("/jobs/{job_id}")
def get_job(job_id: str) -> dict:
    """Return a background job's status and result."""

    try:
        job = Job.fetch(
            job_id,
            connection=redis_connection,
        )
    except NoSuchJobError:
        raise HTTPException(
            status_code=404,
            detail="Job not found",
        )

    return {
        "job_id": job.id,
        "status": job.get_status(refresh=True).value,
        "result": job.result,
    }


