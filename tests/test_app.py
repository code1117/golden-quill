import pytest

from app import add_document, documents, list_documents


def test_add_document():
    documents.clear()

    document = add_document(
        title="Python Notes",
        content="Python supports functions.",
    )

    assert document == {
        "id": 1,
        "title": "Python Notes",
        "content": "Python supports functions.",
    }

    assert documents == [document]


def test_add_document_rejects_empty_title():
    documents.clear()

    with pytest.raises(
        ValueError,
        match="Document title cannot be empty",
    ):
        add_document("", "Useful content")


def test_add_document_rejects_empty_content():
    documents.clear()

    with pytest.raises(
        ValueError,
        match="Document content cannot be empty",
    ):
        add_document("Python Notes", "   ")


def test_list_documents():
    documents.clear()

    first = add_document("Python Notes", "Python basics.")
    second = add_document("SQL Notes", "SQL basics.")

    assert list_documents() == [first, second]


def test_list_documents_cannot_modify_stored_documents():
    documents.clear()

    add_document("Python Notes", "Python basics.")

    result = list_documents()
    result.clear()

    assert len(documents) == 1


def test_list_documents_cannot_modify_stored_document():
    documents.clear()

    add_document("Python Notes", "Python basics.")

    result = list_documents()
    result[0]["title"] = "Changed"

    assert documents[0]["title"] == "Python Notes"

