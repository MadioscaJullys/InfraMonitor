Requirements
- Python 3.13
- Pydantic v2
- Poetry for dependency management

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
