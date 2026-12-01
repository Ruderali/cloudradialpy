"""Flexible asset types, fields and assets.

Uses the native ``/v2`` routes. CloudRadial also serves an IT Glue-compatible JSON:API
surface under ``/compatibility/``; that is not wrapped here.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Optional

from ..models import FlexibleAsset, FlexibleAssetField, FlexibleAssetType
from .odata import ODataMixin, unwrap


class FlexibleAssetMixin(ODataMixin):
    """Structured documentation records, organised by type."""

    def list_flexible_asset_types(self, **query: Any) -> list[FlexibleAssetType]:
        return self._odata_models("flexibleassettype", FlexibleAssetType, **query)

    def get_flexible_asset_type(
        self, type_id: int, *, include_fields: bool = True
    ) -> FlexibleAssetType:
        return self._get_model(
            f"v2/flexible-asset-type/{type_id}",
            FlexibleAssetType,
            params={"includeFields": str(include_fields).lower()},
        )

    def create_flexible_asset_type(self, data: Mapping[str, Any]) -> Any:
        return unwrap(self.post("v2/flexible-asset-type", json=dict(data)))

    def list_flexible_asset_fields(
        self, type_id: Optional[int] = None, **query: Any
    ) -> list[FlexibleAssetField]:
        if type_id is not None:
            query["filter"] = f"flexibleAssetTypeId eq {int(type_id)}"
        return self._odata_models("flexibleassetfield", FlexibleAssetField, **query)

    def create_flexible_asset_field(self, data: Mapping[str, Any]) -> Any:
        return unwrap(self.post("v2/flexible-asset-field", json=dict(data)))

    # ------------------------------------------------------------------ assets

    def list_flexible_assets(
        self,
        *,
        type_id: Optional[int] = None,
        company_id: Optional[int] = None,
        filter: Optional[str] = None,
        **query: Any,
    ) -> list[FlexibleAsset]:
        clauses = [c for c in (filter,) if c]
        if type_id is not None:
            clauses.append(f"flexibleAssetTypeId eq {int(type_id)}")
        if company_id is not None:
            clauses.append(f"companyId eq {int(company_id)}")
        return self._odata_models(
            "flexibleasset", FlexibleAsset, filter=" and ".join(clauses) or None, **query
        )

    def get_flexible_asset(self, asset_id: int) -> FlexibleAsset:
        return self._get_model(f"v2/flexible-asset/{asset_id}", FlexibleAsset)

    def create_flexible_asset(self, data: Mapping[str, Any]) -> Any:
        """Create an asset from a ``CreateFlexibleAssetRequest`` body."""
        return unwrap(self.post("v2/flexible-asset", json=dict(data)))

    def update_flexible_asset(self, asset_id: int, data: Mapping[str, Any]) -> Any:
        return unwrap(self.patch(f"v2/flexible-asset/{asset_id}", json=dict(data)))

    def delete_flexible_asset(self, asset_id: int) -> Any:
        return unwrap(self.delete(f"v2/flexible-asset/{asset_id}"))
