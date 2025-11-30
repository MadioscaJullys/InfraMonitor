from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from . import monitoringMetrics_schema
from . import monitoringMetrics_service
from datetime import timezone

router = APIRouter(prefix="/metrics", tags=["Monitoring"])

@router.post("/", response_model=monitoringMetrics_schema.MetricResponse, status_code=status.HTTP_201_CREATED)
def create_metric(metric: monitoringMetrics_schema.MetricCreate, db: Session = Depends(get_db)):
    try:
        return monitoringMetrics_service.register_metric(db, metric.dict())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[monitoringMetrics_schema.MetricResponse])
def list_metrics(db: Session = Depends(get_db)):
    metrics = monitoringMetrics_service.list_metrics(db)
    # Ensure all returned datetimes are timezone-aware (UTC) so frontend parses correctly
    try:
        for m in metrics:
            if getattr(m, "data_hora", None) is not None and getattr(m.data_hora, "tzinfo", None) is None:
                m.data_hora = m.data_hora.replace(tzinfo=timezone.utc)
    except Exception:
        pass
    return metrics

@router.get("/device/{device_id}", response_model=list[monitoringMetrics_schema.MetricResponse])
def list_metrics_by_device(device_id: int, db: Session = Depends(get_db)):
    metrics = monitoringMetrics_service.list_metrics_by_device(db, device_id)
    # Ensure timezone-awareness for returned datetimes
    try:
        for m in metrics:
            if getattr(m, "data_hora", None) is not None and getattr(m.data_hora, "tzinfo", None) is None:
                m.data_hora = m.data_hora.replace(tzinfo=timezone.utc)
    except Exception:
        pass
    return metrics
