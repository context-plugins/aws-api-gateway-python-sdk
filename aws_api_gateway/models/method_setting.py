from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unauthorized_cache_control_header_strategy import UnauthorizedCacheControlHeaderStrategyOrStr


class MethodSetting(SdkBaseModel):
    metrics_enabled: Optional[bool] = Field(default=UNSET, alias="metricsEnabled")
    """Specifies whether Amazon CloudWatch metrics are enabled for this method."""

    logging_level: Optional[str] = Field(default=UNSET, alias="loggingLevel")
    """Specifies the logging level for this method, which affects the log entries pushed to Amazon CloudWatch Logs.
    Valid values are OFF, ERROR, and INFO. Choose ERROR to write only error-level entries to CloudWatch Logs, or choose
    INFO to include all ERROR events as well as extra informational events."""

    data_trace_enabled: Optional[bool] = Field(default=UNSET, alias="dataTraceEnabled")
    """Specifies whether data trace logging is enabled for this method, which affects the log entries pushed to Amazon
    CloudWatch Logs. This can be useful to troubleshoot APIs, but can result in logging sensitive data. We recommend
    that you don't enable this option for production APIs."""

    throttling_burst_limit: Optional[int] = Field(default=UNSET, alias="throttlingBurstLimit")
    """Specifies the throttling burst limit."""

    throttling_rate_limit: Optional[float] = Field(default=UNSET, alias="throttlingRateLimit")
    """Specifies the throttling rate limit."""

    caching_enabled: Optional[bool] = Field(default=UNSET, alias="cachingEnabled")
    """Specifies whether responses should be cached and returned for requests. A cache cluster must be enabled on the
    stage for responses to be cached."""

    cache_ttl_in_seconds: Optional[int] = Field(default=UNSET, alias="cacheTtlInSeconds")
    """Specifies the time to live (TTL), in seconds, for cached responses. The higher the TTL, the longer the response
    will be cached."""

    cache_data_encrypted: Optional[bool] = Field(default=UNSET, alias="cacheDataEncrypted")
    """Specifies whether the cached responses are encrypted."""

    require_authorization_for_cache_control: Optional[bool] = Field(
        default=UNSET, alias="requireAuthorizationForCacheControl"
    )
    """Specifies whether authorization is required for a cache invalidation request."""

    unauthorized_cache_control_header_strategy: Optional[UnauthorizedCacheControlHeaderStrategyOrStr] = Field(
        default=UNSET, alias="unauthorizedCacheControlHeaderStrategy"
    )
    """Specifies how to handle unauthorized requests for cache invalidation."""


class MethodSettingDict(TypedDict):
    metrics_enabled: NotRequired[bool]
    logging_level: NotRequired[str]
    data_trace_enabled: NotRequired[bool]
    throttling_burst_limit: NotRequired[int]
    throttling_rate_limit: NotRequired[float]
    caching_enabled: NotRequired[bool]
    cache_ttl_in_seconds: NotRequired[int]
    cache_data_encrypted: NotRequired[bool]
    require_authorization_for_cache_control: NotRequired[bool]
    unauthorized_cache_control_header_strategy: NotRequired[UnauthorizedCacheControlHeaderStrategyOrStr]
