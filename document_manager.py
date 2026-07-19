
# DocumentManager and business logic

class DocumentManager:
    def __init__(self) -> None:
        self._documents: list[dict] = []
        self._next_document_id = 1

    def add_document(self, title: str, content: str) -> dict:
        if not title.strip():
            raise ValueError("Document title cannot be empty")

        if not content.strip():
            raise ValueError("Document content cannot be empty")

        document = {
            "id": self._next_document_id,
            "title": title,
            "content": content,
        }

        self._next_document_id += 1
        self._documents.append(document)

        return document.copy()

    def list_documents(self) -> list[dict]:
        return [document.copy() for document in self._documents]

    def get_document(self, document_id: int) -> dict | None:
        for document in self._documents:
            if document["id"] == document_id:
                return document.copy()

        return None

    def search_documents(self, keyword: str) -> list[dict]:
        normalized_keyword = keyword.strip().lower()

        if not normalized_keyword:
            return []

        return [
            document.copy()
            for document in self._documents
            if normalized_keyword in document["title"].lower()
            or normalized_keyword in document["content"].lower()
        ]

    def delete_document(self, document_id: int) -> bool:
        for index, document in enumerate(self._documents):
            if document["id"] == document_id:
                self._documents.pop(index)
                return True

        return False