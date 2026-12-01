"""Endpoints (devices reported by the CloudRadial agent), applications and custom properties."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from mspcore import FromDictMixin


@dataclass
class Endpoint(FromDictMixin):
    company_endpoint_id: int
    company_id: Optional[int] = None
    name: Optional[str] = None
    machine_name: Optional[str] = None
    serial_number: Optional[str] = None
    manufacturer: Optional[str] = None
    model: Optional[str] = None
    os: Optional[str] = None
    os_version: Optional[str] = None
    edition: Optional[str] = None
    is_server: Optional[bool] = None
    is_virtual: Optional[bool] = None
    user_name: Optional[str] = None
    last_email: Optional[str] = None
    internal_ip: Optional[str] = None
    external_ip: Optional[str] = None
    mac_address: Optional[str] = None
    anti_virus: Optional[str] = None
    agent_version: Optional[str] = None
    last_sync: Optional[datetime] = None
    last_check_in: Optional[datetime] = None


@dataclass
class EndpointApplication(FromDictMixin):
    endpoint_application_id: int
    endpoint_id: Optional[int] = None
    company_id: Optional[int] = None
    name: Optional[str] = None
    publisher: Optional[str] = None
    category: Optional[str] = None
    display: Optional[str] = None
    install_date: Optional[str] = None
    estimated_size: Optional[int] = None


@dataclass
class EndpointCustomProperty(FromDictMixin):
    name: str
    value: Optional[str] = None
    data_type: Optional[str] = None
    endpoint_custom_property_id: Optional[int] = None
    company_endpoint_id: Optional[int] = None
    serial_number: Optional[str] = None
    machine_name: Optional[str] = None
    manufacturer: Optional[str] = None
