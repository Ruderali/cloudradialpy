"""Licences and the Microsoft 365 views CloudRadial builds from client tenants."""

from __future__ import annotations

from typing import Any, Optional

from ..models import License, M365AdminRole, M365Group, M365Tenant, UserLicense
from .odata import ODataMixin, unwrap, unwrap_items


class Microsoft365Mixin(ODataMixin):
    """Licence counts, tenants, secure score, groups and admin roles."""

    def list_licenses(self, company_id: Optional[int] = None, **query: Any) -> list[License]:
        if company_id is not None:
            query["filter"] = f"companyId eq {int(company_id)}"
        return self._odata_models("license", License, **query)

    def get_license(self, license_id: int, company_id: Optional[int] = None) -> License:
        params = {"companyId": company_id} if company_id is not None else None
        return self._get_model(f"v2/license/{license_id}", License, params=params)

    def list_user_licenses(
        self, *, user_id: Optional[str] = None, license_id: Optional[int] = None, **query: Any
    ) -> list[UserLicense]:
        clauses = []
        if user_id is not None:
            clauses.append(f"userId eq '{user_id}'")
        if license_id is not None:
            clauses.append(f"licenseId eq {int(license_id)}")
        if clauses:
            query["filter"] = " and ".join(clauses)
        return self._odata_models("userlicense", UserLicense, **query)

    def list_m365_tenants(self) -> list[M365Tenant]:
        return M365Tenant.from_list(unwrap_items(self.get("v2/m365/tenant")))

    def get_m365_secure_score(self, tenant_id: str) -> Any:
        """Secure score controls for a tenant (raw ``SecureScoreControlsResponse``)."""
        return unwrap(self.get(f"v2/m365/tenant/{tenant_id}/securescore"))

    def list_m365_groups(self, company_id: int) -> list[M365Group]:
        return M365Group.from_list(unwrap_items(self.get(f"v2/m365/company/{company_id}/group")))

    def list_m365_admin_roles(self, company_id: int) -> list[M365AdminRole]:
        return M365AdminRole.from_list(
            unwrap_items(self.get(f"v2/m365/company/{company_id}/role"))
        )
