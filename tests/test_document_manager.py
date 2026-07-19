
# DocumentManager class / business-logic tests

import pytest

from document_manager import DocumentManager



@pytest.fixture
def manager() -> DocumentManager:
    return DocumentManager()


def test_add_document(manager):
    document = manager.add_document(
        title="Python Notes",
        content="Python supports functions.",
    )

    assert document == {
        "id": 1,
        "title": "Python Notes",
        "content": "Python supports functions.",
    }

    assert manager.list_documents() == [document]


def test_add_document_rejects_empty_title(manager):
    with pytest.raises(
        ValueError,
        match="Document title cannot be empty",
    ):
        manager.add_document("", "Useful content")


def test_add_document_rejects_empty_content(manager):
    with pytest.raises(
        ValueError,
        match="Document content cannot be empty",
    ):
        manager.add_document("Python Notes", "   ")


def test_list_documents(manager):
    first = manager.add_document("Python Notes", "Python basics.")
    second = manager.add_document("SQL Notes", "SQL basics.")

    assert manager.list_documents() == [first, second]


def test_list_documents_cannot_clear_internal_list(manager):
    manager.add_document("Python Notes", "Python basics.")

    result = manager.list_documents()
    result.clear()

    assert len(manager.list_documents()) == 1


def test_list_documents_cannot_modify_internal_document(manager):
    manager.add_document("Python Notes", "Python basics.")

    result = manager.list_documents()
    result[0]["title"] = "Changed"

    stored_document = manager.get_document(1)

    assert stored_document["title"] == "Python Notes"


def test_get_document_by_id(manager):
    added = manager.add_document("Python Notes", "Python basics.")

    result = manager.get_document(added["id"])

    assert result == added


def test_get_document_returns_none_when_missing(manager):
    result = manager.get_document(999)

    assert result is None


def test_get_document_cannot_modify_internal_document(manager):
    manager.add_document("Python Notes", "Python basics.")

    result = manager.get_document(1)
    result["title"] = "Changed"

    stored_document = manager.get_document(1)

    assert stored_document["title"] == "Python Notes"


def test_search_documents_by_title(manager):
    python_document = manager.add_document(
        "Python Notes",
        "Programming basics.",
    )
    manager.add_document("SQL Notes", "Database basics.")

    result = manager.search_documents("python")

    assert result == [python_document]


def test_search_documents_by_content(manager):
    python_document = manager.add_document(
        "Programming Notes",
        "Python supports functions.",
    )

    result = manager.search_documents("functions")

    assert result == [python_document]


def test_search_documents_is_case_insensitive(manager):
    document = manager.add_document(
        "Python Notes",
        "Programming basics.",
    )

    result = manager.search_documents("PYTHON")

    assert result == [document]


def test_search_documents_returns_empty_list_when_no_match(manager):
    manager.add_document("Python Notes", "Programming basics.")

    result = manager.search_documents("kubernetes")

    assert result == []


def test_delete_existing_document(manager):
    added = manager.add_document("Python Notes", "Python basics.")

    result = manager.delete_document(added["id"])

    assert result is True
    assert manager.list_documents() == []


def test_delete_missing_document(manager):
    result = manager.delete_document(999)

    assert result is False


def test_document_ids_are_not_reused_after_deletion(manager):
    first = manager.add_document("First", "First content")
    second = manager.add_document("Second", "Second content")

    manager.delete_document(first["id"])

    third = manager.add_document("Third", "Third content")

    assert second["id"] != third["id"]
    assert third["id"] == 3