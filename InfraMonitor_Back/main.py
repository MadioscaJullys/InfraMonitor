from fastapi import FastAPI
from core.config import settings
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import asyncio
from core.monitor import ping_devices
from core.routers.auth import router as auth_router
from domain.users.users_controller import router as users_router
from domain.roles.roles_controller import router as roles_router
from domain.logs.logs_controller import router as logs_router
from domain.alerts.alerts_controller import router as alerts_router
from domain.devices.devices_controller import router as devices_router
from domain.monitoring_metrics.monitoringMetrics_controller import router as monitoringMetrics_router
from domain.network_interfaces.networkInterfaces_controller import router as networkInterfaces_router
from domain.connections.connections_controller import router as connections_router
from domain.actions.actions_controller import router as actions_router
from domain.users.users_model import User
from domain.roles.roles_model import Role
from domain.devices.devices_model import Device
from domain.monitoring_metrics.monitoringMetrics_model import Metric
from domain.logs.logs_model import EventLog
from domain.alerts.alerts_model import Alert
from domain.network_interfaces.networkInterfaces_model import NetworkInterface
from domain.connections.connections_model import Connection
from domain.actions.actions_model import ActionHistory
import monitoring_service
from database import Base, engine, get_db

app = FastAPI(
    title="INFRAMONITORTCC API",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
)

app.include_router(users_router, prefix="/api")
app.include_router(auth_router, prefix="/api")
app.include_router(roles_router, prefix="/api")
app.include_router(logs_router, prefix="/api")
app.include_router(alerts_router, prefix="/api")
app.include_router(devices_router, prefix="/api")
app.include_router(monitoringMetrics_router, prefix="/api")
app.include_router(networkInterfaces_router, prefix="/api")
app.include_router(connections_router, prefix="/api")
app.include_router(actions_router, prefix="/api")

# Serve a interface frontend estática (HTML/JS/CSS).
# Frontend está em uma pasta sibling `InfraMonitor_Front`.
FRONT_DIR = Path(__file__).resolve().parent.parent / "InfraMonitor_Front"
if FRONT_DIR.exists():
    app.mount("/", StaticFiles(directory=str(FRONT_DIR), html=True), name="static")


@app.get("/api")
def root():
    return {"message": "API INFRAMONITORTCC funcionando!"}


if __name__ == "__main__":
    # Start the Uvicorn server when running `python main.py`.
    # Provide a helpful message if uvicorn is not installed in the environment.
    try:
        import uvicorn

        uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
    except ImportError:
        print("Uvicorn is required to run the server. Install it with 'poetry add uvicorn' or 'pip install uvicorn'")


# Create tables on application startup (development convenience).
# This will run when the ASGI server triggers FastAPI startup events.
@app.on_event("startup")
def on_startup():
    try:
        # Creates any tables that don't yet exist. Use migrations (Alembic) for production.
        Base.metadata.create_all(bind=engine)
    except Exception as exc:  # pragma: no cover - runtime DB availability
        # Print a friendly message; don't crash import-time operations.
        print(f"Warning: could not create tables on startup: {exc}")


@app.on_event("startup")
async def start_monitor():
    # Start ping devices background task only when explicitly enabled.
    if settings.ENABLE_MONITORING:
        # Start the new synchronous monitoring loop in a background thread
        monitoring_service.start_background_monitoring()

# NOTE: `monitoring_loop` uses the FastAPI `get_db` dependency which is a
# synchronous generator in `database.py`. That caused a runtime TypeError when
# used as an async context manager. The project already runs `ping_devices()`
# (in `core.monitor`) which performs pinging using the synchronous session.
# To avoid startup crashes, we do not start `monitoring_loop` here. If you
# later refactor `get_db` to provide an async session, re-enable this startup
# task.
