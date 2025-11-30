from pydantic_settings import BaseSettings
from pydantic import ValidationError, ConfigDict
from pathlib import Path
import sys


class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ENABLE_MONITORING: int = 1
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Use Pydantic v2 ConfigDict instead of class-based Config
    # Resolve the .env file relative to this module so loading works
    # even when the process CWD is the repository root.
    # .env is located in the package root (InfraMonitor_Back/.env)
    model_config = ConfigDict(env_file=str(Path(__file__).resolve().parent.parent / ".env"))


def _load_settings() -> Settings:
    """Instantiate Settings with a friendly error message on validation failure.

    Exits the process with a clear message if required environment variables are missing.
    """
    try:
        return Settings()
    except ValidationError as exc:  # pragma: no cover - runtime configuration error
        msg_lines = ["Invalid environment configuration for Settings:"]
        try:
            errors = exc.errors()
            for err in errors:
                loc = ".".join(map(str, err.get("loc", []))) or "<unknown>"
                msg = err.get("msg", str(err))
                msg_lines.append(f"- {loc}: {msg}")
        except Exception:
            msg_lines.append(str(exc))

        msg_lines.append("")
        msg_lines.append("Ensure required environment variables are set (for example, create a .env file).")
        msg_lines.append("Required: DATABASE_URL, SECRET_KEY")
        full = "\n".join(msg_lines)
        print(full, file=sys.stderr)
        sys.exit(1)


settings = _load_settings()
