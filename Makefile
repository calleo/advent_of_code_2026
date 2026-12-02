test:
	uv run pytest

format:
	uv run ruff format

fix:
	uv run ruff check --fix --unsafe-fixes

lint:
	uv run ruff check

typecheck:
	uv run ty check

ci: lint test typecheck

uv:
	uv lock
	uv sync --locked --all-packages --all-groups
