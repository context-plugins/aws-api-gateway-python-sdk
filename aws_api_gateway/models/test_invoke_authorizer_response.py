from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestInvokeAuthorizerResponse(SdkBaseModel):
    client_status: Optional[int] = Field(default=UNSET, alias="clientStatus")
    """The HTTP status code that the client would have received. Value is 0 if the authorizer succeeded."""

    log: Optional[str] = UNSET
    """The API Gateway execution log for the test authorizer request."""

    latency: Optional[int] = UNSET
    """The execution latency, in ms, of the test authorizer request."""

    principal_id: Optional[str] = Field(default=UNSET, alias="principalId")
    """The principal identity returned by the Authorizer"""

    policy: Optional[str] = UNSET
    """The JSON policy document returned by the Authorizer"""

    authorization: Optional[dict[str, Any]] = UNSET
    """The authorization response."""

    claims: Optional[dict[str, str]] = UNSET
    """The open identity claims, with any supported custom attributes, returned from the Cognito Your User Pool
    configured for the API."""


class TestInvokeAuthorizerResponseDict(TypedDict):
    client_status: NotRequired[int]
    log: NotRequired[str]
    latency: NotRequired[int]
    principal_id: NotRequired[str]
    policy: NotRequired[str]
    authorization: NotRequired[dict[str, Any]]
    claims: NotRequired[dict[str, str]]
