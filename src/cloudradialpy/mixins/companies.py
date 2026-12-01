"""Companies, company groups and group membership."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Optional

from ..models import Company, CompanyGroup, CompanyGroupMember
from .odata import ODataMixin, odata_quote, unwrap


class CompanyMixin(ODataMixin):
    """Client companies (tenants) in the portal."""

    def list_companies(self, *, filter: Optional[str] = None, **query: Any) -> list[Company]:
        """List companies. Extra keyword args go to :meth:`odata_query`."""
        return self._odata_models("company", Company, filter=filter, **query)

    def get_company(self, company_id: int) -> Company:
        return self._get_model(f"v2/company/{company_id}", Company)

    def find_company(self, name: str) -> Optional[Company]:
        """First company whose name matches exactly, or ``None``."""
        found = self.list_companies(filter=f"name eq {odata_quote(name)}", max_items=1)
        return found[0] if found else None

    def create_company(self, data: Mapping[str, Any]) -> Any:
        """Create a company from a ``CompanyRequest`` body. Returns the raw response data."""
        return unwrap(self.post("v2/company", json=dict(data)))

    def update_company(self, company_id: int, data: Mapping[str, Any]) -> Any:
        """PATCH a company with the given fields."""
        return unwrap(self.patch(f"v2/company/{company_id}", json=dict(data)))

    def delete_company(self, company_id: int) -> Any:
        return unwrap(self.delete(f"v2/company/{company_id}"))

    # ------------------------------------------------------------------ groups

    def list_company_groups(self, **query: Any) -> list[CompanyGroup]:
        return self._odata_models("companygroup", CompanyGroup, **query)

    def get_company_group(self, company_group_id: int) -> CompanyGroup:
        return self._get_model(f"v2/companygroup/{company_group_id}", CompanyGroup)

    def list_company_group_members(
        self, company_group_id: Optional[int] = None, **query: Any
    ) -> list[CompanyGroupMember]:
        """Group/company links, optionally for one group."""
        if company_group_id is not None:
            query["filter"] = f"companyGroupId eq {int(company_group_id)}"
        return self._odata_models("companygroupcompany", CompanyGroupMember, **query)

    def add_company_to_group(self, company_group_id: int, company_id: int) -> Any:
        return unwrap(
            self.post(
                "v2/companygroupcompany",
                json={"companyGroupId": company_group_id, "companyId": company_id},
            )
        )

    def remove_company_from_group(self, company_group_id: int, company_id: int) -> Any:
        return unwrap(self.delete(f"v2/companygroupcompany/{company_group_id}/{company_id}"))
