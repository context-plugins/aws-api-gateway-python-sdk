from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2VpclinksRequestUpdateVpcLink(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the VPC link."""


class V2VpclinksRequestUpdateVpcLinkDict(TypedDict):
    name: NotRequired[str]
