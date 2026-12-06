from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestapisRequestvalidatorsRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the to-be-created RequestValidator."""

    validate_request_body: Optional[bool] = Field(default=UNSET, alias="validateRequestBody")
    """A Boolean flag to indicate whether to validate request body according to the configured model schema for the
    method (true) or not (false)."""

    validate_request_parameters: Optional[bool] = Field(default=UNSET, alias="validateRequestParameters")
    """A Boolean flag to indicate whether to validate request parameters, true, or not false."""


class RestapisRequestvalidatorsRequestDict(TypedDict):
    name: NotRequired[str]
    validate_request_body: NotRequired[bool]
    validate_request_parameters: NotRequired[bool]
