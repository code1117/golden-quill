import pytest

from app import add_document, documents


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