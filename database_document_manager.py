"""Stores and manages documents in PostgreSQL."""

from sqlalchemy import or_, select

from database import SessionLocal
from models import Document


class DatabaseDocumentManager:
    """Provides document operations using PostgreSQL."""

    def add_document(self, title: str, content: str) -> dict:
        """Create and return a document."""

        if not title.strip():
            raise ValueError("Document title cannot be empty")

        if not content.strip():
            raise ValueError("Document content cannot be empty")

        with SessionLocal() as session:
            document = Document(title=title, content=content)

            session.add(document)
            session.commit()
            session.refresh(document)

            return self._to_dict(document)

    def list_documents(self) -> list[dict]:
        """Return all documents."""

        with SessionLocal() as session:
            documents = session.scalars(
                select(Document).order_by(Document.id)
            ).all()

            return [self._to_dict(document) for document in documents]

    def get_document(self, document_id: int) -> dict | None:
        """Return one document by its ID."""

        with SessionLocal() as session:
            document = session.get(Document, document_id)

            if document is None:
                return None

            return self._to_dict(document)

    def search_documents(self, keyword: str) -> list[dict]:
        """Return documents containing the keyword."""

        keyword = keyword.strip()

        if not keyword:
            return []

        with SessionLocal() as session:
            documents = session.scalars(
                select(Document)
                .where(
                    or_(
                        Document.title.ilike(f"%{keyword}%"),
                        Document.content.ilike(f"%{keyword}%"),
                    )
                )
                .order_by(Document.id)
            ).all()

            return [self._to_dict(document) for document in documents]

    def delete_document(self, document_id: int) -> bool:
        """Delete a document and return whether it existed."""

        with SessionLocal() as session:
            document = session.get(Document, document_id)

            if document is None:
                return False

            session.delete(document)
            session.commit()

            return True

    @staticmethod
    def _to_dict(document: Document) -> dict:
        """Convert a database document into normal Python data."""

        return {
            "id": document.id,
            "title": document.title,
            "content": document.content,
        }