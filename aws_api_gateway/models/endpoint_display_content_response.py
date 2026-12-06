from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EndpointDisplayContentResponse(SdkBaseModel):
    body: Optional[str] = Field(default=UNSET, alias="Body")
    """The API documentation."""

    endpoint: str = Field(alias="Endpoint")
    """The URL to invoke your REST API."""

    operation_name: Optional[str] = Field(default=UNSET, alias="OperationName")
    """The operation name."""


class EndpointDisplayContentResponseDict(TypedDict):
    body: NotRequired[str]
    endpoint: str
    operation_name: NotRequired[str]
