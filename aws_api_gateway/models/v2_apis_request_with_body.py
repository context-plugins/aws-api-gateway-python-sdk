from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V2ApisRequestWithBody(SdkBaseModel):
    body: str = Field(alias="Body")
    """The OpenAPI definition. Supported only for HTTP APIs."""


class V2ApisRequestWithBodyDict(TypedDict):
    body: str
