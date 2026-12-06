from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SdkConfigurationProperty(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of a an SdkType configuration property."""

    friendly_name: Optional[str] = Field(default=UNSET, alias="friendlyName")
    """The user-friendly name of an SdkType configuration property."""

    description: Optional[str] = UNSET
    """The description of an SdkType configuration property."""

    required: Optional[bool] = UNSET
    """A boolean flag of an SdkType configuration property to indicate if the associated SDK configuration property is
    required (true) or not (false)."""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """The default value of an SdkType configuration property."""


class SdkConfigurationPropertyDict(TypedDict):
    name: NotRequired[str]
    friendly_name: NotRequired[str]
    description: NotRequired[str]
    required: NotRequired[bool]
    default_value: NotRequired[str]
