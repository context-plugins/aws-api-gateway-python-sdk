from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestInvokeMethodResponse(SdkBaseModel):
    status: Optional[int] = UNSET
    """The HTTP status code."""

    body: Optional[str] = UNSET
    """The body of the HTTP response."""

    headers: Optional[dict[str, str]] = UNSET
    """The headers of the HTTP response."""

    multi_value_headers: Optional[dict[str, Any]] = Field(default=UNSET, alias="multiValueHeaders")
    """The headers of the HTTP response as a map from string to list of values."""

    log: Optional[str] = UNSET
    """The API Gateway execution log for the test invoke request."""

    latency: Optional[int] = UNSET
    """The execution latency, in ms, of the test invoke request."""


class TestInvokeMethodResponseDict(TypedDict):
    status: NotRequired[int]
    body: NotRequired[str]
    headers: NotRequired[dict[str, str]]
    multi_value_headers: NotRequired[dict[str, Any]]
    log: NotRequired[str]
    latency: NotRequired[int]
