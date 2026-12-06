from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .request_validator import RequestValidator, RequestValidatorDict


class RequestValidators(SdkBaseModel):
    items: Optional[list[RequestValidator]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class RequestValidatorsDict(TypedDict):
    items: NotRequired[list[RequestValidatorDict]]
    position: NotRequired[str]
