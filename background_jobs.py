
"""Contains background tasks run by RQ workers."""


from database_document_manager import DatabaseDocumentManager


manager = DatabaseDocumentManager()


def process_document(document_id: int) -> dict:
    """Read a document, count its words, and return the result."""

    document = manager.get_document(document_id)

    if document is None:
        raise ValueError("Document not found")

    return {
        "document_id": document["id"],
        "title": document["title"],
        "word_count": len(document["content"].split()),
    }