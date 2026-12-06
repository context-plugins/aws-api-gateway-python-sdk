from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Identity(SdkBaseModel):
    source_ip: str = Field(alias="SourceIp")
    """The source IP address of the TCP connection making the request to API Gateway."""

    user_agent: str = Field(alias="UserAgent")
    """The User Agent of the API caller."""


class IdentityDict(TypedDict):
    source_ip: str
    user_agent: str
