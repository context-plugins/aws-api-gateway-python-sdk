from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest(SdkBaseModel):
    response_parameters: Optional[dict[str, bool]] = Field(default=UNSET, alias="responseParameters")
    """A key-value map specifying required or optional response parameters that API Gateway can send back to the caller.
    A key defines a method response header name and the associated value is a Boolean flag indicating whether the method
    response parameter is required or not. The method response header names must match the pattern of
    method.response.header.{name}, where name is a valid and unique header name. The response parameter names defined
    here are available in the integration response to be mapped from an integration response header expressed in
    integration.response.header.{name}, a static val"""

    response_models: Optional[dict[str, str]] = Field(default=UNSET, alias="responseModels")
    """Specifies the Model resources used for the response's content type. Response models are represented as a
    key/value map, with a content type as the key and a Model name as the value."""


class RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict(TypedDict):
    response_parameters: NotRequired[dict[str, bool]]
    response_models: NotRequired[dict[str, str]]
