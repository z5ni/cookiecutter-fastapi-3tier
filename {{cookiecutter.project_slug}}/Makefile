.PHONY: help install test lint format type-check clean dev run

help: ## Show this help
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies
	uv sync --all-extras

install-dev: ## Install development dependencies
	uv sync --all-extras --dev

test: ## Run tests
	uv run pytest

test-cov: ## Run tests with coverage
	uv run pytest --cov={{cookiecutter.app_name}} --cov-report=html --cov-report=term-missing

lint: ## Run linting
	uv run ruff check .

lint-fix: ## Run linting with auto-fix
	uv run ruff check --fix .

format: ## Format code
	uv run black .
	uv run ruff format .

format-check: ## Check code formatting
	uv run black --check .
	uv run ruff format --check .

type-check: ## Run type checking
	uv run mypy {{cookiecutter.app_name}}

toml-sort: ## Sort TOML files
	uv run toml-sort pyproject.toml --all

toml-sort-check: ## Check TOML file sorting
	uv run toml-sort pyproject.toml --all --check

quality: lint format-check type-check toml-sort-check ## Run all quality checks

pre-commit-install: ## Install pre-commit hooks
	uv run pre-commit install

pre-commit: ## Run pre-commit on all files
	uv run pre-commit run --all-files

clean: ## Clean cache and build artifacts
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/ dist/ .coverage htmlcov/ .pytest_cache/ .mypy_cache/ .ruff_cache/

run: ## Run the application
	uv run uvicorn {{cookiecutter.app_name}}.main:app --reload

script-test: ## Run test script (fix + test)
	./scripts/test.sh

script-check: ## Run check script (check only)
	./scripts/check.sh

dev: install-dev pre-commit-install ## Setup development environment

build: ## Build Docker image
	docker build -t {{cookiecutter.project_slug}} .

docker-run: ## Run application in Docker
	docker run -p 8000:8000 {{cookiecutter.project_slug}}