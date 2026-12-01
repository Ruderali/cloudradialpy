"""Service catalog items and their questions."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from mspcore import FromDictMixin


@dataclass
class CatalogItem(FromDictMixin):
    company_catalog_id: int
    company_id: Optional[int] = None
    subject: Optional[str] = None
    category: Optional[str] = None
    short_description: Optional[str] = None
    description: Optional[str] = None
    catalog_usage: Optional[str] = None
    is_needs_approval: Optional[bool] = None
    price: Optional[float] = None
    psa_board: Optional[str] = None
    psa_type: Optional[str] = None
    psa_sub_type: Optional[str] = None
    psa_item: Optional[str] = None
    psa_priority: Optional[str] = None
    order: Optional[int] = None
    date_created: Optional[datetime] = None


@dataclass
class CatalogQuestion(FromDictMixin):
    company_catalog_question_id: int
    company_catalog_id: Optional[int] = None
    company_id: Optional[int] = None
    label: Optional[str] = None
    type: Optional[str] = None
    options: Optional[str] = None
    default_value: Optional[str] = None
    placeholder: Optional[str] = None
    order: Optional[int] = None
    is_required: Optional[bool] = None
    custom_field_name: Optional[str] = None
    is_deleted: Optional[bool] = None
