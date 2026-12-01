"""The :class:`CloudRadialClient`."""

from __future__ import annotations

from typing import Any, ClassVar, Optional, Union

from mspcore import BasicAuth, HTTPClient, SecretString

from ._version import __version__
from .exceptions import ERROR_MAP, CloudRadialConfigurationError
from .mixins import (
    CatalogMixin,
    CompanyMixin,
    EndpointMixin,
    FlexibleAssetMixin,
    Microsoft365Mixin,
    ODataMixin,
    UserMixin,
    WebhookMixin,
)

#: Known regional API hosts. The partner portal shows the right one under
#: Settings > API; pass ``base_url`` directly if yours is not listed.
REGIONS = {
    "us": "https://api.us.cloudradial.com",
    "eu": "https://api.eu.cloudradial.com",
    "uk": "https://api.uk.cloudradial.com",
    "au": "https://api.au.cloudradial.com",
    "ca": "https://api.ca.cloudradial.com",
}

DEFAULT_REGION = "us"


def region_url(region: str) -> str:
    """Return the API host for ``region`` (case-insensitive)."""
    try:
        return REGIONS[region.lower()]
    except KeyError:
        raise CloudRadialConfigurationError(
            f"Unknown CloudRadial region {region!r}; expected one of "
            f"{', '.join(sorted(REGIONS))} or pass base_url"
        ) from None


class CloudRadialClient(
    CompanyMixin,
    UserMixin,
    EndpointMixin,
    FlexibleAssetMixin,
    CatalogMixin,
    Microsoft365Mixin,
    WebhookMixin,
    ODataMixin,
    HTTPClient,
):
    """Client for the CloudRadial v2 API.

    Authenticates with HTTP Basic: the API *public key* is the username and the
    *private key* the password.

    Args:
        public_key: API public key.
        private_key: API private key (kept in a :class:`~mspcore.SecretString`).
        region: ``"us"`` (default), ``"eu"``, ``"uk"``, ``"au"`` or ``"ca"``.
        base_url: Full API host; overrides ``region``.
        **kwargs: Passed to :class:`mspcore.HTTPClient` (``timeout``, ``max_retries``, ...).

    Example:
        >>> client = CloudRadialClient.from_env()  # doctest: +SKIP
        >>> for company in client.list_companies(top=5):  # doctest: +SKIP
        ...     print(company.company_id, company.name)
    """

    error_map: ClassVar[Any] = ERROR_MAP
    env_prefix: ClassVar[Optional[str]] = "CLOUDRADIAL"
    env_vars: ClassVar[Any] = {
        "public_key": "PUBLIC_KEY",
        "private_key": "PRIVATE_KEY",
        "region": "REGION",
        "base_url": "BASE_URL",
        "timeout": "TIMEOUT",
        "max_retries": "MAX_RETRIES",
    }
    env_required: ClassVar[Any] = ("public_key", "private_key")
    user_agent: ClassVar[str] = f"cloudradialpy/{__version__}"

    def __init__(
        self,
        public_key: str,
        private_key: Union[str, SecretString],
        *,
        region: str = DEFAULT_REGION,
        base_url: Optional[str] = None,
        **kwargs: Any,
    ) -> None:
        if not public_key or not private_key:
            raise CloudRadialConfigurationError("public_key and private_key are required")
        self.region = region.lower()
        super().__init__(
            base_url or region_url(region),
            auth=BasicAuth(public_key, private_key),
            **kwargs,
        )

    def __repr__(self) -> str:
        return f"CloudRadialClient(base_url={self.base_url!r})"
