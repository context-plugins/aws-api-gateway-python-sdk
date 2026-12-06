from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MethodResponse(SdkBaseModel):
    status_code: Optional[str] = Field(default=UNSET, alias="statusCode")
    """The method response's status code."""

    response_parameters: Optional[dict[str, bool]] = Field(default=UNSET, alias="responseParameters")
    """A key-value map specifying required or optional response parameters that API Gateway can send back to the caller.
    A key defines a method response header and the value specifies whether the associated method response header is
    required or not. The expression of the key must match the pattern method.response.header.{name}, where name is a
    valid and unique header name. API Gateway passes certain integration response data to the method response headers
    specified here according to the mapping you prescribe in the API's IntegrationResponse. The integration response
    data that can be mapped include an"""

    response_models: Optional[dict[str, str]] = Field(default=UNSET, alias="responseModels")
    """Specifies the Model resources used for the response's content-type. Response models are represented as a
    key/value map, with a content-type as the key and a Model name as the value."""


class MethodResponseDict(TypedDict):
    status_code: NotRequired[str]
    response_parameters: NotRequired[dict[str, bool]]
    response_models: NotRequired[dict[str, str]]
