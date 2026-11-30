from datetime import datetime
from ipaddress import IPv4Address
from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator


class DeviceCreate(BaseModel):
    device_id: str = Field(..., examples=["RTR-101"])
    name: str = Field(..., examples=["Branch Router"])
    device_type: Literal["router", "switch", "server"] = Field(..., examples=["router"])
    ip_address: str = Field(..., examples=["192.168.10.1"])
    status: Literal["online", "offline"] = Field("online", examples=["online"])
    location: Optional[str] = Field(None, examples=["Floor 2"])

    @field_validator("ip_address")
    @classmethod
    def validate_ipv4(cls, value: str) -> str:
        IPv4Address(value)
        return value


class DeviceResponse(BaseModel):
    device_id: str
    name: str
    device_type: Literal["router", "switch", "server"]
    ip_address: str
    status: Literal["online", "offline"]
    location: Optional[str] = None


class StatusUpdate(BaseModel):
    status: Literal["online", "offline"] = Field(..., examples=["offline"])


class AlertResponse(BaseModel):
    device_id: str
    message: str
    timestamp: datetime
