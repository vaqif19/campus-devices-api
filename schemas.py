from datetime import date
import ipaddress
from typing import Literal

from pydantic import BaseModel, Field, field_validator

DeviceType = Literal["camera", "access_point", "switch"]


class DeviceCreate(BaseModel):
    device_name: str = Field(..., min_length=3, max_length=50, examples=["Cisco-AP-Bina1-204"])
    device_type: DeviceType = Field(..., examples=["access_point"])
    building_floor: int = Field(..., ge=-1, le=5, examples=[2])
    location: str = Field(..., min_length=2, max_length=100, examples=["Əsas korpus, 204-cü otaq"])
    ip_address: str = Field(..., examples=["192.168.10.24"])
    is_online: bool = Field(default=True)
    last_checked: date = Field(..., examples=["2026-12-18"])

    @field_validator("ip_address")
    @classmethod
    def validate_ipv4(cls, value: str) -> str:
        try:
            ipaddress.IPv4Address(value)
        except ipaddress.AddressValueError as exc:
            raise ValueError("Düzgün IPv4 ünvanı daxil edilməlidir (məs: 192.168.10.24)") from exc
        return value

    @field_validator("last_checked")
    @classmethod
    def validate_not_future(cls, value: date) -> date:
        if value > date.today():
            raise ValueError("Son yoxlanış tarixi gələcək tarix ola bilməz")
        return value


class DeviceResponse(DeviceCreate):
    id: int
