# Doorman

Doorman application skeleton.

## Project Structure

```
doorman/
├── app/
│   ├── api/           # API layer (routes, controllers, schemas)
│   ├── core/          # Core configuration and shared utilities
│   ├── ingestion/     # Data ingestion pipeline
│   ├── agent/         # Agent orchestration layer
│   ├── tools/         # Tool registry and executable tools
│   ├── security/      # Security controls, sandboxing, policy enforcement
│   ├── models/        # Data models and schemas
│   └── services/      # Business service layer
├── tests/
│   ├── unit/          # Unit tests
│   ├── integration/   # Integration tests
│   └── security/      # Security tests
├── attack_corpus/     # Attack corpus artifacts
├── pyproject.toml     # Project metadata and tool configuration
├── .env.example       # Example environment variables
└── README.md          # This file
```

## Setup

1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Activate it:

```bash
# PowerShell
.venv\Scripts\Activate.ps1

# CMD
.venv\Scripts\activate.bat
```

3. Install dependencies:

```bash
pip install -e ".[dev]"
```

4. Copy `.env.example` to `.env` and adjust values:

```bash
copy .env.example .env
```

## Running Tests

```bash
pytest
```

Run a specific test category:

```bash
pytest -m unit
pytest -m integration
pytest -m security
```

## License

MIT