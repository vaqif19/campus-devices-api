from fastapi import APIRouter, Depends, HTTPException, Response, status

from auth import verify_token
import database
from schemas import DeviceCreate, DeviceResponse

router = APIRouter(
    prefix="/devices",
    tags=["Devices"],
    dependencies=[Depends(verify_token)],
)


@router.post("/", response_model=DeviceResponse, status_code=status.HTTP_201_CREATED)
def add_device(device: DeviceCreate) -> dict:
    return database.create_device(device.model_dump())


@router.get("/", response_model=list[DeviceResponse])
def list_devices() -> list[dict]:
    return database.get_all_devices()


@router.get("/{device_id}", response_model=DeviceResponse)
def get_device(device_id: int) -> dict:
    record = database.get_device_by_id(device_id)
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ID={device_id} olan qurğu tapılmadı",
        )
    return record


@router.delete("/{device_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_device(device_id: int) -> Response:
    deleted = database.delete_device(device_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ID={device_id} olan qurğu tapılmadı",
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
