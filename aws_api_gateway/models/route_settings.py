from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.logging_level import LoggingLevelOrStr


class RouteSettings(SdkBaseModel):
    data_trace_enabled: Optional[bool] = Field(default=UNSET, alias="DataTraceEnabled")
    """Specifies whether (true) or not (false) data trace logging is enabled for this route. This property affects the
    log entries pushed to Amazon CloudWatch Logs. Supported only for WebSocket APIs."""

    detailed_metrics_enabled: Optional[bool] = Field(default=UNSET, alias="DetailedMetricsEnabled")
    """Specifies whether detailed metrics are enabled."""

    logging_level: Optional[LoggingLevelOrStr] = Field(default=UNSET, alias="LoggingLevel")
    """Specifies the logging level for this route: INFO, ERROR, or OFF. This property affects the log entries pushed to
    Amazon CloudWatch Logs. Supported only for WebSocket APIs."""

    throttling_burst_limit: Optional[int] = Field(default=UNSET, alias="ThrottlingBurstLimit")
    """Specifies the throttling burst limit."""

    throttling_rate_limit: Optional[float] = Field(default=UNSET, alias="ThrottlingRateLimit")
    """Specifies the throttling rate limit."""


class RouteSettingsDict(TypedDict):
    data_trace_enabled: NotRequired[bool]
    detailed_metrics_enabled: NotRequired[bool]
    logging_level: NotRequired[LoggingLevelOrStr]
    throttling_burst_limit: NotRequired[int]
    throttling_rate_limit: NotRequired[float]
