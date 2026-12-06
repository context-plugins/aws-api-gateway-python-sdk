from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sdk_configuration_property import SdkConfigurationProperty, SdkConfigurationPropertyDict


class SdkType(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of an SdkType instance."""

    friendly_name: Optional[str] = Field(default=UNSET, alias="friendlyName")
    """The user-friendly name of an SdkType instance."""

    description: Optional[str] = UNSET
    """The description of an SdkType."""

    configuration_properties: Optional[list[SdkConfigurationProperty]] = Field(
        default=UNSET, alias="configurationProperties"
    )
    """A list of configuration properties of an SdkType."""


class SdkTypeDict(TypedDict):
    id: NotRequired[str]
    friendly_name: NotRequired[str]
    description: NotRequired[str]
    configuration_properties: NotRequired[list[SdkConfigurationPropertyDict]]
