documents = []


def add_document(title: str, content: str) -> dict:
    if not title.strip():
        raise ValueError("Document title cannot be empty")

    if not content.strip():
        raise ValueError("Document content cannot be empty")

    document = {
        "id": len(documents) + 1,
        "title": title,
        "content": content,
    }

    documents.append(document)
    return document


def list_documents() -> list[dict]:
    return [document.copy() for document in documents]


def get_document(document_id: int) -> dict | None:
    for document in documents:
        if document["id"] == document_id:
            return document.copy()

    return None


def search_documents(keyword: str) -> list[dict]:
    normalized_keyword = keyword.strip().lower()

    if not normalized_keyword:
        return []

    return [
        document.copy()
        for document in documents
        if normalized_keyword in document["title"].lower()
        or normalized_keyword in document["content"].lower()
    ]


def delete_document(document_id: int) -> bool:
    for index, document in enumerate(documents):
        if document["id"] == document_id:
            documents.pop(index)
            return True

    return False


if __name__ == "__main__":
    document = add_document(
        title="Python Notes",
        content="Python supports functions and classes.",
    )

    print(document)
    print(documents)