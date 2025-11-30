from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from domain.logs import logs_schema, logs_service
from database import get_db
from datetime import timezone

router = APIRouter(prefix="/logs", tags=["Logs"])

@router.post("/", response_model=logs_schema.LogResponse)
def create_log(log: logs_schema.LogCreate, db: Session = Depends(get_db)):
    return logs_service.create_log(db, log.dict())

@router.get("/", response_model=list[logs_schema.LogResponse])
def list_logs(db: Session = Depends(get_db)):
    logs = logs_service.list_logs(db)
    # Ensure datetimes are timezone-aware (UTC) so JSON serialization includes offset.
    for l in logs:
        try:
            if l.data_hora and l.data_hora.tzinfo is None:
                l.data_hora = l.data_hora.replace(tzinfo=timezone.utc)
        except Exception:
            pass
    return logs
