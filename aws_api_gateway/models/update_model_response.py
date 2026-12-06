from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateModelResponse(SdkBaseModel):
    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The content-type for the model, for example, "application/json"."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the model."""

    model_id: Optional[str] = Field(default=UNSET, alias="ModelId")
    """The model identifier."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the model. Must be alphanumeric."""

    schema_value: Optional[str] = Field(default=UNSET, alias="Schema")
    """The schema for the model. For application/json models, this should be JSON schema draft 4 model."""


class UpdateModelResponseDict(TypedDict):
    content_type: NotRequired[str]
    description: NotRequired[str]
    model_id: NotRequired[str]
    name: NotRequired[str]
    schema_value: NotRequired[str]
