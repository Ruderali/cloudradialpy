"""CloudRadial exception tree, mapped onto mspcore's so either can be caught."""

from mspcore import (
    APIError,
    AuthenticationError,
    ConfigurationError,
    ForbiddenError,
    MSPError,
    NotFoundError,
    RateLimitError,
    ServerError,
    ValidationError,
    build_error_map,
)

__all__ = [
    "CloudRadialError",
    "CloudRadialAuthenticationError",
    "CloudRadialForbiddenError",
    "CloudRadialAPIError",
    "CloudRadialNotFoundError",
    "CloudRadialRateLimitError",
    "CloudRadialServerError",
    "CloudRadialValidationError",
    "CloudRadialConfigurationError",
    "ERROR_MAP",
]


class CloudRadialError(MSPError):
    """Base class for every error raised by cloudradialpy."""


class CloudRadialAuthenticationError(CloudRadialError, AuthenticationError):
    """401: the public/private key pair was rejected."""


class CloudRadialForbiddenError(CloudRadialError, ForbiddenError):
    """403: the key pair is valid but lacks access to this resource."""


class CloudRadialAPIError(CloudRadialError, APIError):
    """Any other non-2xx response."""


class CloudRadialNotFoundError(CloudRadialAPIError, NotFoundError):
    """404: the record or route does not exist."""


class CloudRadialRateLimitError(CloudRadialAPIError, RateLimitError):
    """429 after retries were exhausted."""


class CloudRadialServerError(CloudRadialAPIError, ServerError):
    """5xx after retries were exhausted."""


class CloudRadialValidationError(CloudRadialError, ValidationError):
    """Bad input caught client-side, or a payload that would not parse."""


class CloudRadialConfigurationError(CloudRadialError, ConfigurationError):
    """Missing or invalid client configuration (keys, region, base URL)."""


ERROR_MAP = build_error_map(
    CloudRadialError,
    CloudRadialAuthenticationError,
    CloudRadialForbiddenError,
    CloudRadialAPIError,
    CloudRadialNotFoundError,
    CloudRadialRateLimitError,
    CloudRadialServerError,
    CloudRadialValidationError,
    CloudRadialConfigurationError,
)
