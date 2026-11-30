from fastapi import APIRouter, HTTPException, status

from app.models import AlertResponse, DeviceCreate, DeviceResponse, StatusUpdate
from app.repositories.device_repository import (
    DeviceAlreadyExistsError,
    DeviceNotFoundError,
)

router = APIRouter(tags=["devices"])
service = None


def configure(service_instance):
    global service
    service = service_instance


@router.post("/devices", response_model=DeviceResponse, status_code=status.HTTP_201_CREATED,
             responses={409: {"description": "Device ID already exists"}})
def register_device(payload: DeviceCreate):
    try:
        return service.register(payload.model_dump())
    except DeviceAlreadyExistsError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.get("/devices", response_model=list[DeviceResponse])
def list_devices():
    return service.list()


@router.get("/devices/{device_id}", response_model=DeviceResponse,
            responses={404: {"description": "Device not found"}})
def get_device(device_id: str):
    try:
        return service.get(device_id)
    except DeviceNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.patch("/devices/{device_id}/status", response_model=DeviceResponse,
              responses={404: {"description": "Device not found"}})
def update_status(device_id: str, payload: StatusUpdate):
    try:
        return service.update_status(device_id, payload.status)
    except DeviceNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/alerts", response_model=list[AlertResponse])
def list_alerts():
    return service.list_alerts()


@router.get("/health")
def health():
    return {"status": "ok"}
