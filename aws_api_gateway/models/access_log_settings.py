from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessLogSettings(SdkBaseModel):
    format: Optional[str] = UNSET
    """A single line format of the access logs of data, as specified by selected $context variables. The format must
    include at least $context.requestId."""

    destination_arn: Optional[str] = Field(default=UNSET, alias="destinationArn")
    """The Amazon Resource Name (ARN) of the CloudWatch Logs log group or Kinesis Data Firehose delivery stream to
    receive access logs. If you specify a Kinesis Data Firehose delivery stream, the stream name must begin with
    amazon-apigateway-."""


class AccessLogSettingsDict(TypedDict):
    format: NotRequired[str]
    destination_arn: NotRequired[str]
