from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from domain.alerts import alerts_schema, alerts_service
from database import get_db
from datetime import timezone

router = APIRouter(prefix="/alerts", tags=["Alerts"])


@router.post("/", response_model=alerts_schema.AlertResponse, status_code=status.HTTP_201_CREATED)
def create_alert(alert: alerts_schema.AlertCreate, db: Session = Depends(get_db)):
    return alerts_service.create_alert(db, alert.dict())


@router.get("/", response_model=list[alerts_schema.AlertResponse])
def list_alerts(
    status: str | None = Query(None, description="Filter by status: 'aberto' or 'resolvido'"),
    limit: int = Query(50, ge=1, le=1000),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    alerts = alerts_service.list_alerts(db, status=status, limit=limit, offset=offset)
    for a in alerts:
        try:
            if a.data_hora and a.data_hora.tzinfo is None:
                a.data_hora = a.data_hora.replace(tzinfo=timezone.utc)
        except Exception:
            pass
        # sanitize mensagem values that are empty or literal 'undefined' or 'none'
        try:
            msg = getattr(a, "mensagem", None)
            if not msg or str(msg).strip().lower() in ("undefined", "none"):
                a.mensagem = f"Alerta (id:{a.id})"
        except Exception:
            pass
    return alerts


@router.get("/device/{device_id}", response_model=list[alerts_schema.AlertResponse])
def list_alerts_by_device(device_id: int, db: Session = Depends(get_db)):
    return alerts_service.list_alerts_by_device(db, device_id)


@router.put("/{alert_id}/{status}", response_model=alerts_schema.AlertResponse)
def update_alert_status(alert_id: int, status: str, db: Session = Depends(get_db)):
    try:
        # Debug log to verify the PUT request reaches the controller
        try:
            print(f"[alerts_controller] update_alert_status called: id={alert_id}, status={status}")
        except Exception:
            pass
        return alerts_service.update_alert_status(db, alert_id, status)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
