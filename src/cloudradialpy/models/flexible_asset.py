"""Flexible asset types, fields and assets (structured documentation records)."""

import json
from dataclasses import dataclass, field
from typing import Any, Optional

from mspcore import FromDictMixin


@dataclass
class FlexibleAssetField(FromDictMixin):
    id: int
    flexible_asset_type_id: Optional[int] = None
    order: Optional[int] = None
    name: Optional[str] = None
    name_key: Optional[str] = None
    kind: Optional[str] = None
    hint: Optional[str] = None
    required: Optional[bool] = None
    use_for_title: Optional[bool] = None
    show_in_list: Optional[bool] = None


@dataclass
class FlexibleAssetType(FromDictMixin):
    id: int
    name: Optional[str] = None
    description: Optional[str] = None
    icon: Optional[str] = None
    show_in_menu: Optional[bool] = None
    fields: list[FlexibleAssetField] = field(default_factory=list)


@dataclass
class FlexibleAsset(FromDictMixin):
    id: int
    flexible_asset_type_id: Optional[int] = None
    company_id: Optional[int] = None
    name: Optional[str] = None
    resource_url: Optional[str] = None
    traits_json: Optional[str] = None

    @property
    def traits(self) -> dict[str, Any]:
        """``traits_json`` decoded; ``{}`` when empty or not valid JSON."""
        if not self.traits_json:
            return {}
        try:
            value = json.loads(self.traits_json)
        except ValueError:
            return {}
        return value if isinstance(value, dict) else {}
