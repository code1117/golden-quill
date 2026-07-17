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


if __name__ == "__main__":
    document = add_document(
        title="Python Notes",
        content="Python supports functions and classes.",
    )

    print(document)
    print(documents)