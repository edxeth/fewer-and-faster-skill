lint:
	python -m ruff check .
release-check: lint
	python -m pytest tests
	python -m pytest tests/compat
