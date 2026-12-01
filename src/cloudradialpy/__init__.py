"""cloudradialpy - Python client for the CloudRadial v2 API.

Example:
    >>> from cloudradialpy import CloudRadialClient
    >>> client = CloudRadialClient.from_env()  # doctest: +SKIP
    >>> client.list_companies(top=10)  # doctest: +SKIP
"""

import logging

from ._version import __version__
from .client import DEFAULT_REGION, REGIONS, CloudRadialClient, region_url
from .exceptions import (
    CloudRadialAPIError,
    CloudRadialAuthenticationError,
    CloudRadialConfigurationError,
    CloudRadialError,
    CloudRadialForbiddenError,
    CloudRadialNotFoundError,
    CloudRadialRateLimitError,
    CloudRadialServerError,
    CloudRadialValidationError,
)
from .mixins import odata_params, odata_quote

logging.getLogger(__name__).addHandler(logging.NullHandler())

__all__ = [
    "__version__",
    "CloudRadialClient",
    "REGIONS",
    "DEFAULT_REGION",
    "region_url",
    "odata_params",
    "odata_quote",
    "CloudRadialError",
    "CloudRadialAuthenticationError",
    "CloudRadialForbiddenError",
    "CloudRadialAPIError",
    "CloudRadialNotFoundError",
    "CloudRadialRateLimitError",
    "CloudRadialServerError",
    "CloudRadialValidationError",
    "CloudRadialConfigurationError",
]
