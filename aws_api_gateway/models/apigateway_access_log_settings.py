from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApigatewayAccessLogSettings(SdkBaseModel):
    destination_arn: Optional[str] = Field(default=UNSET, alias="DestinationArn")
    """The ARN of the CloudWatch Logs log group to receive access logs."""

    format: Optional[str] = Field(default=UNSET, alias="Format")
    """A single line format of the access logs of data, as specified by selected $context variables. The format must
    include at least $context.requestId."""


class ApigatewayAccessLogSettingsDict(TypedDict):
    destination_arn: NotRequired[str]
    format: NotRequired[str]
