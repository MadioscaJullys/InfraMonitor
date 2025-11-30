# InfraMonitorTCC

Project README (minimal).

Requirements
- Python >= 3.13
- Pydantic 2.x (the project uses Pydantic v2 and `pydantic-settings` for BaseSettings)
- Poetry for dependency management (optional)

Quick start

1. Install dependencies with Poetry:

```powershell
poetry install --no-root
poetry add pydantic-settings
```

2. Create a `.env` file in the project root with the required variables:

```env
DATABASE_URL=sqlite:///./test.db
SECRET_KEY=dev_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

3. Run the app with Uvicorn (development):

```powershell
poetry run uvicorn main:app --reload
```

Tests

Run the test suite with:

```powershell
poetry run pytest -q
```

Notes
- This project has been migrated to Pydantic v2. All models use `model_config` / `ConfigDict` and expect `pydantic-settings` for settings.
- SQLAlchemy imports are aligned with SQLAlchemy 2.0 recommendations.

Replace this README with more detailed documentation as needed.
