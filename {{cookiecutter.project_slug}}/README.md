# {{cookiecutter.project_name}}

{{cookiecutter.description}}

## Quick Start

```bash
# Install dependencies
uv sync --dev

# Run server
uv run uvicorn {{cookiecutter.app_name}}.main:app --reload

# Run tests
./scripts/test.sh

# Code quality
./scripts/check.sh
```

## API Docs

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Architecture

3-tier pattern:
- **API** (`{{cookiecutter.app_name}}/api/`): FastAPI endpoints
- **Service** (`{{cookiecutter.app_name}}/services/`): Business logic
- **Repository** (`{{cookiecutter.app_name}}/repositories/`): Data access

## Configuration

Copy `.env.example` to `.env` and configure:
- `DATABASE_URL`: Database connection
- `SECRET_KEY`: Security key
- `LOG_LEVEL`: Logging level

## Development

```bash
# Add dependencies
uv add package-name
uv add --dev dev-package

# Testing
uv run pytest
uv run pytest --cov={{cookiecutter.app_name}}

# Code quality
uv run black .
uv run ruff check --fix .
uv run mypy {{cookiecutter.app_name}}
```

## Docker

```bash
docker-compose up
```

## License

{{cookiecutter.license}}