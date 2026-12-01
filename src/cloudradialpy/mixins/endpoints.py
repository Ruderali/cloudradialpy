"""Endpoints, installed applications and endpoint custom properties."""

from __future__ import annotations

from typing import Any, Optional
from urllib.parse import quote

from ..models import Endpoint, EndpointApplication, EndpointCustomProperty
from .odata import ODataMixin, unwrap


def _seg(value: str) -> str:
    return quote(str(value), safe="")


class EndpointMixin(ODataMixin):
    """Devices reported by the CloudRadial agent."""

    def list_endpoints(
        self, company_id: Optional[int] = None, *, filter: Optional[str] = None, **query: Any
    ) -> list[Endpoint]:
        clauses = [c for c in (filter,) if c]
        if company_id is not None:
            clauses.append(f"companyId eq {int(company_id)}")
        return self._odata_models(
            "endpoint", Endpoint, filter=" and ".join(clauses) or None, **query
        )

    def get_endpoint(self, endpoint_id: int) -> Endpoint:
        return self._get_model(f"v2/endpoint/id/{endpoint_id}", Endpoint)

    def get_endpoint_by_serial(self, serial_number: str) -> Endpoint:
        return self._get_model(f"v2/endpoint/{_seg(serial_number)}", Endpoint)

    def delete_endpoint(self, endpoint_id: int) -> Any:
        return unwrap(self.delete(f"v2/endpoint/id/{endpoint_id}"))

    def update_endpoint_warranty(self, serial_number: str) -> Any:
        """Ask CloudRadial to refresh warranty data for a device."""
        return unwrap(self.post(f"v2/endpoint/{_seg(serial_number)}/update-warranty"))

    # ------------------------------------------------------------------ applications

    def list_endpoint_applications(
        self, endpoint_id: Optional[int] = None, **query: Any
    ) -> list[EndpointApplication]:
        if endpoint_id is not None:
            query["filter"] = f"endpointId eq {int(endpoint_id)}"
        return self._odata_models("endpointapplication", EndpointApplication, **query)

    # ------------------------------------------------------------------ custom properties

    def list_endpoint_custom_properties(self, **query: Any) -> list[EndpointCustomProperty]:
        return self._odata_models("endpointcustomproperty", EndpointCustomProperty, **query)

    def get_endpoint_custom_property(self, serial_number: str, name: str) -> EndpointCustomProperty:
        return self._get_model(
            f"v2/endpoint/{_seg(serial_number)}/custom-property/{_seg(name)}",
            EndpointCustomProperty,
        )

    def set_endpoint_custom_property(
        self, serial_number: str, name: str, value: Any, data_type: str = "string"
    ) -> Any:
        """Create or replace a custom property on a device (PUT)."""
        return unwrap(
            self.put(
                f"v2/endpoint/{_seg(serial_number)}/custom-property/{_seg(name)}",
                json={"name": name, "value": None if value is None else str(value), "dataType": data_type},
            )
        )

    def delete_endpoint_custom_property(self, serial_number: str, name: str) -> Any:
        return unwrap(
            self.delete(f"v2/endpoint/{_seg(serial_number)}/custom-property/{_seg(name)}")
        )
