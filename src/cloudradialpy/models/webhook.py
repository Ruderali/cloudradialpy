"""Webhook actions (outbound calls fired by catalog items) and their runs."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Optional

from mspcore import FromDictMixin


@dataclass
class WebhookAction(FromDictMixin):
    action_id: int
    name: Optional[str] = None
    description: Optional[str] = None
    type: Optional[str] = None
    is_enabled: Optional[bool] = None
    url: Optional[str] = None
    method: Optional[str] = None
    headers: list[dict[str, Any]] = field(default_factory=list)
    has_signing_secret: Optional[bool] = None
    last_run_status: Optional[str] = None
    last_run_utc: Optional[datetime] = None


@dataclass
class WebhookActionRun(FromDictMixin):
    run_id: int
    action_id: Optional[int] = None
    action_name: Optional[str] = None
    status: Optional[str] = None
    is_test: Optional[bool] = None
    catalog_item_name: Optional[str] = None
    ticket_number: Optional[str] = None
    user_name: Optional[str] = None
    attempts: Optional[int] = None
    started_utc: Optional[datetime] = None
    completed_utc: Optional[datetime] = None
    last_status_code: Optional[str] = None
