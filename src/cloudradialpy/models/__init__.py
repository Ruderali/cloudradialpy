"""Dataclass models. Each has a tolerant ``from_dict()`` (unknown keys ignored)."""

from .catalog import CatalogItem, CatalogQuestion
from .company import Company, CompanyGroup, CompanyGroupMember
from .endpoint import Endpoint, EndpointApplication, EndpointCustomProperty
from .flexible_asset import FlexibleAsset, FlexibleAssetField, FlexibleAssetType
from .microsoft365 import License, M365AdminRole, M365Group, M365Tenant, UserLicense
from .user import Role, RoleAssignment, User
from .webhook import WebhookAction, WebhookActionRun

__all__ = [
    "CatalogItem",
    "CatalogQuestion",
    "Company",
    "CompanyGroup",
    "CompanyGroupMember",
    "Endpoint",
    "EndpointApplication",
    "EndpointCustomProperty",
    "FlexibleAsset",
    "FlexibleAssetField",
    "FlexibleAssetType",
    "License",
    "M365AdminRole",
    "M365Group",
    "M365Tenant",
    "UserLicense",
    "Role",
    "RoleAssignment",
    "User",
    "WebhookAction",
    "WebhookActionRun",
]
