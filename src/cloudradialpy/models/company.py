"""Company and company group models."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from mspcore import FromDictMixin


@dataclass
class Company(FromDictMixin):
    company_id: int
    name: Optional[str] = None
    psa_identifier: Optional[str] = None
    psa_key: Optional[int] = None
    endpoint_count: Optional[int] = None
    agent_file_name: Optional[str] = None
    data_agent_url: Optional[str] = None


@dataclass
class CompanyGroup(FromDictMixin):
    company_group_id: int
    group: Optional[str] = None
    partner_id: Optional[int] = None
    date_created: Optional[datetime] = None
    date_modified: Optional[datetime] = None
    is_deleted: Optional[bool] = None


@dataclass
class CompanyGroupMember(FromDictMixin):
    company_group_id: int
    company_id: int
    partner_id: Optional[int] = None
    date_created: Optional[datetime] = None
    company: Optional[Company] = None
    company_group: Optional[CompanyGroup] = None
