from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequestValidator(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of this RequestValidator."""

    name: Optional[str] = UNSET
    """The name of this RequestValidator"""

    validate_request_body: Optional[bool] = Field(default=UNSET, alias="validateRequestBody")
    """A Boolean flag to indicate whether to validate a request body according to the configured Model schema."""

    validate_request_parameters: Optional[bool] = Field(default=UNSET, alias="validateRequestParameters")
    """A Boolean flag to indicate whether to validate request parameters (true) or not (false)."""


class RequestValidatorDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    validate_request_body: NotRequired[bool]
    validate_request_parameters: NotRequired[bool]
