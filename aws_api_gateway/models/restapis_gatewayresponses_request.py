from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestapisGatewayresponsesRequest(SdkBaseModel):
    status_code: Optional[str] = Field(default=UNSET, alias="statusCode")
    """The HTTP status code of the GatewayResponse."""

    response_parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="responseParameters")
    """Response parameters (paths, query strings and headers) of the GatewayResponse as a string-to-string map of
    key-value pairs."""

    response_templates: Optional[dict[str, str]] = Field(default=UNSET, alias="responseTemplates")
    """Response templates of the GatewayResponse as a string-to-string map of key-value pairs."""


class RestapisGatewayresponsesRequestDict(TypedDict):
    status_code: NotRequired[str]
    response_parameters: NotRequired[dict[str, str]]
    response_templates: NotRequired[dict[str, str]]
