from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2VpclinksRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the VPC link."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """A list of security group IDs for the VPC link."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """A list of subnet IDs to include in the VPC link."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A list of tags."""


class V2VpclinksRequestDict(TypedDict):
    name: str
    security_group_ids: NotRequired[list[str]]
    subnet_ids: list[str]
    tags: NotRequired[dict[str, str]]
