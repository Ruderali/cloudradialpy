"""API-domain mixins composed into :class:`~cloudradialpy.CloudRadialClient`."""

from .catalog import CatalogMixin
from .companies import CompanyMixin
from .endpoints import EndpointMixin
from .flexible_assets import FlexibleAssetMixin
from .microsoft365 import Microsoft365Mixin
from .odata import ODataMixin, odata_params, odata_quote
from .users import UserMixin
from .webhooks import WebhookMixin

__all__ = [
    "CatalogMixin",
    "CompanyMixin",
    "EndpointMixin",
    "FlexibleAssetMixin",
    "Microsoft365Mixin",
    "ODataMixin",
    "UserMixin",
    "WebhookMixin",
    "odata_params",
    "odata_quote",
]
