from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestapisAuthorizersRequestTestInvokeAuthorizer(SdkBaseModel):
    headers: Optional[dict[str, str]] = UNSET
    """A key-value map of headers to simulate an incoming invocation request. This is where the incoming authorization
    token, or identity source, should be specified."""

    multi_value_headers: Optional[dict[str, Any]] = Field(default=UNSET, alias="multiValueHeaders")
    """The headers as a map from string to list of values to simulate an incoming invocation request. This is where the
    incoming authorization token, or identity source, may be specified."""

    path_with_query_string: Optional[str] = Field(default=UNSET, alias="pathWithQueryString")
    """The URI path, including query string, of the simulated invocation request. Use this to specify path parameters
    and query string parameters."""

    body: Optional[str] = UNSET
    """The simulated request body of an incoming invocation request."""

    stage_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="stageVariables")
    """A key-value map of stage variables to simulate an invocation on a deployed Stage."""

    additional_context: Optional[dict[str, str]] = Field(default=UNSET, alias="additionalContext")
    """A key-value map of additional context variables."""


class RestapisAuthorizersRequestTestInvokeAuthorizerDict(TypedDict):
    headers: NotRequired[dict[str, str]]
    multi_value_headers: NotRequired[dict[str, Any]]
    path_with_query_string: NotRequired[str]
    body: NotRequired[str]
    stage_variables: NotRequired[dict[str, str]]
    additional_context: NotRequired[dict[str, str]]
