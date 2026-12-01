"""Service catalog items and catalog questions (read-focused)."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Optional

from ..models import CatalogItem, CatalogQuestion
from .odata import ODataMixin, unwrap


class CatalogMixin(ODataMixin):
    """The request catalog users see in the portal.

    Reads are the main use. ``create_catalog_item`` / ``update_catalog_item`` are thin
    pass-throughs: build the body from the ``CompanyCatalogRequest`` schema.
    """

    def list_catalog_items(
        self, company_id: Optional[int] = None, *, filter: Optional[str] = None, **query: Any
    ) -> list[CatalogItem]:
        clauses = [c for c in (filter,) if c]
        if company_id is not None:
            clauses.append(f"companyId eq {int(company_id)}")
        return self._odata_models(
            "catalog", CatalogItem, filter=" and ".join(clauses) or None, **query
        )

    def get_catalog_item(self, catalog_id: int) -> CatalogItem:
        return self._get_model(f"v2/catalog/{catalog_id}", CatalogItem)

    def list_catalog_questions(
        self, catalog_id: Optional[int] = None, **query: Any
    ) -> list[CatalogQuestion]:
        if catalog_id is not None:
            query["filter"] = f"companyCatalogId eq {int(catalog_id)}"
        query.setdefault("orderby", "order")
        return self._odata_models("catalogquestion", CatalogQuestion, **query)

    def get_catalog_question(
        self, question_id: int, company_id: Optional[int] = None
    ) -> CatalogQuestion:
        params = {"companyId": company_id} if company_id is not None else None
        return self._get_model(f"v2/catalogquestion/{question_id}", CatalogQuestion, params=params)

    def create_catalog_item(self, data: Mapping[str, Any]) -> Any:
        return unwrap(self.post("v2/catalog", json=dict(data)))

    def update_catalog_item(self, catalog_id: int, data: Mapping[str, Any]) -> Any:
        return unwrap(self.patch(f"v2/catalog/{catalog_id}", json=dict(data)))
