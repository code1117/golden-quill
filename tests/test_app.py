import pytest

from app import add_document, documents, get_document, list_documents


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


def test_list_documents_cannot_clear_internal_list():
    documents.clear()

    add_document("Python Notes", "Python basics.")

    result = list_documents()
    result.clear()

    assert len(documents) == 1


def test_list_documents_cannot_modify_internal_document():
    documents.clear()

    add_document("Python Notes", "Python basics.")

    result = list_documents()
    result[0]["title"] = "Changed"

    assert documents[0]["title"] == "Python Notes"


def test_get_document_by_id():
    documents.clear()

    added = add_document("Python Notes", "Python basics.")

    result = get_document(added["id"])

    assert result == added


def test_get_document_returns_none_when_missing():
    documents.clear()

    result = get_document(999)

    assert result is None


def test_get_document_cannot_modify_internal_document():
    documents.clear()

    add_document("Python Notes", "Python basics.")

    result = get_document(1)
    result["title"] = "Changed"

    assert documents[0]["title"] == "Python Notes"

