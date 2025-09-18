# FastAPI 3-tier

Cookiecutter template for FastAPI with 3-tier architecture (API → Service → Repository).

## Features

- 3-tier architecture (API/Service/Repository)
- Modern Python 3.11+ with async/await
- Multiple databases (SQLite/PostgreSQL/MySQL/MongoDB)
- Code quality tools (Black, Ruff, MyPy)
- uv package manager
- Docker & GitHub Actions
- pytest with coverage

## Quick Start

```bash
# Install cookiecutter
pip install cookiecutter

# Generate project
cookiecutter https://github.com/zion/cookiecutter-fastapi-3tier
```

## Usage

```bash
cd your-project

# Install dependencies
uv sync --dev

# Run dev server
uv run uvicorn app.main:app --reload

# Run tests & checks
./scripts/test.sh
./scripts/check.sh
```

## Structure

```
app/
├── api/v1/          # API endpoints
├── services/        # Business logic
├── repositories/    # Data access
├── models/          # Data models
├── core/            # Config, logging, database
└── main.py         # FastAPI app
```

## License

MIT