"""Licences and Microsoft 365 data CloudRadial syncs from client tenants."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Optional

from mspcore import FromDictMixin


@dataclass
class License(FromDictMixin):
    license_id: int
    company_id: Optional[int] = None
    sku_id: Optional[str] = None
    name: Optional[str] = None
    friendly_name: Optional[str] = None
    vendor: Optional[str] = None
    source: Optional[str] = None
    cost: Optional[float] = None
    billing_cycle: Optional[str] = None
    renewal_date: Optional[datetime] = None
    consumed_units: Optional[int] = None
    enabled_units: Optional[int] = None
    available_units: Optional[int] = None
    assigned_user_count: Optional[int] = None


@dataclass
class UserLicense(FromDictMixin):
    user_license_id: int
    user_id: Optional[str] = None
    license_id: Optional[int] = None
    company_id: Optional[int] = None
    sku_id: Optional[str] = None
    source: Optional[str] = None


@dataclass
class M365Tenant(FromDictMixin):
    microsoft_tenant_id: int
    name: Optional[str] = None
    domain_name: Optional[str] = None
    tenant_id: Optional[str] = None
    company_id: Optional[str] = None
    licensed_users: Optional[int] = None
    secure_score: Optional[float] = None
    secure_score_max: Optional[float] = None
    secure_score_percentage: Optional[float] = None


@dataclass
class M365Group(FromDictMixin):
    company365_group_id: int
    company_id: Optional[int] = None
    m365_group_id: Optional[str] = None
    display_name: Optional[str] = None
    member_count: Optional[int] = None
    is_excluded_from_sync: Optional[bool] = None


@dataclass
class M365AdminRole(FromDictMixin):
    object_id: str
    display_name: Optional[str] = None
    description: Optional[str] = None
    role_template_id: Optional[str] = None
    company_office_role_id: Optional[int] = None
    members: list[dict[str, Any]] = field(default_factory=list)
