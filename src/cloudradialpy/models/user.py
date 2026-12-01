"""Portal users, roles and role assignments."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from mspcore import FromDictMixin


@dataclass
class User(FromDictMixin):
    user_id: str
    email: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    display_name: Optional[str] = None
    user_name: Optional[str] = None
    company_id: Optional[int] = None
    department: Optional[str] = None
    title: Optional[str] = None
    phone_number: Optional[str] = None
    mobile_phone: Optional[str] = None
    psa_key: Optional[int] = None
    is_deleted: Optional[bool] = None
    date_created: Optional[datetime] = None
    date_modified: Optional[datetime] = None


@dataclass
class Role(FromDictMixin):
    role_id: str
    name: Optional[str] = None
    description: Optional[str] = None
    is_default: Optional[bool] = None
    is_system: Optional[bool] = None
    is_protected: Optional[bool] = None
    is_partner_role: Optional[bool] = None
    is_company_admin_role: Optional[bool] = None
    has_users: Optional[bool] = None


@dataclass
class RoleAssignment(FromDictMixin):
    role_assignment_id: int
    role_id: Optional[str] = None
    role_name: Optional[str] = None
    scope_type: Optional[str] = None
    scope_id: Optional[str] = None
    member_type: Optional[str] = None
    user_id: Optional[str] = None
    user_group_id: Optional[str] = None
    m365_group_id: Optional[str] = None
    source: Optional[str] = None
