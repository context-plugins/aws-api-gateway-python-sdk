from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisplayContentOverrides(SdkBaseModel):
    body: Optional[str] = Field(default=UNSET, alias="Body")
    """By default, this is the documentation of your REST API from API Gateway. You can provide custom documentation to
    override this value."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """The URL for your REST API. By default, API Gateway uses the default execute API endpoint. You can provide a
    custom domain to override this value."""

    operation_name: Optional[str] = Field(default=UNSET, alias="OperationName")
    """The operation name of the product REST endpoint."""


class DisplayContentOverridesDict(TypedDict):
    body: NotRequired[str]
    endpoint: NotRequired[str]
    operation_name: NotRequired[str]
