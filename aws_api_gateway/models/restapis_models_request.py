from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestapisModelsRequest(SdkBaseModel):
    name: str
    """The name of the model. Must be alphanumeric."""

    description: Optional[str] = UNSET
    """The description of the model."""

    schema_value: Optional[str] = Field(default=UNSET, alias="schema")
    """The schema for the model. For application/json models, this should be JSON schema draft 4 model. The maximum size
    of the model is 400 KB."""

    content_type: str = Field(alias="contentType")
    """The content-type for the model."""


class RestapisModelsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    schema_value: NotRequired[str]
    content_type: str
