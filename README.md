# Golden Quill

Golden Quill is a document-processing and search platform built incrementally from first principles.

The project starts as a small in-memory Python application and will gradually evolve into a tested, observable, scalable production system. Each new component will be introduced only after encountering the problem it solves.

## Current functionality

* Create an in-memory document
* Validate the document title and content
* Reject empty or whitespace-only values
* Test expected and invalid behaviour using pytest

## Running the application

```bash
uv run python app.py
```

## Running the tests

```bash
uv run python -m pytest
```

## Current project structure

```text
golden-quill/
├── app.py
├── tests/
│   └── test_app.py
├── README.md
├── pyproject.toml
├── uv.lock
├── .python-version
└── .gitignore
```
