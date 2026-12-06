from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApigatewayTlsConfig(SdkBaseModel):
    server_name_to_verify: Optional[str] = Field(default=UNSET, alias="ServerNameToVerify")
    """If you specify a server name, API Gateway uses it to verify the hostname on the integration's certificate. The
    server name is also included in the TLS handshake to support Server Name Indication (SNI) or virtual hosting."""


class ApigatewayTlsConfigDict(TypedDict):
    server_name_to_verify: NotRequired[str]
