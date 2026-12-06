from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod(SdkBaseModel):
    path_with_query_string: Optional[str] = Field(default=UNSET, alias="pathWithQueryString")
    """The URI path, including query string, of the simulated invocation request. Use this to specify path parameters
    and query string parameters."""

    body: Optional[str] = UNSET
    """The simulated request body of an incoming invocation request."""

    headers: Optional[dict[str, str]] = UNSET
    """A key-value map of headers to simulate an incoming invocation request."""

    multi_value_headers: Optional[dict[str, Any]] = Field(default=UNSET, alias="multiValueHeaders")
    """The headers as a map from string to list of values to simulate an incoming invocation request."""

    client_certificate_id: Optional[str] = Field(default=UNSET, alias="clientCertificateId")
    """A ClientCertificate identifier to use in the test invocation. API Gateway will use the certificate when making
    the HTTPS request to the defined back-end endpoint."""

    stage_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="stageVariables")
    """A key-value map of stage variables to simulate an invocation on a deployed Stage."""


class RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict(TypedDict):
    path_with_query_string: NotRequired[str]
    body: NotRequired[str]
    headers: NotRequired[dict[str, str]]
    multi_value_headers: NotRequired[dict[str, Any]]
    client_certificate_id: NotRequired[str]
    stage_variables: NotRequired[dict[str, str]]
