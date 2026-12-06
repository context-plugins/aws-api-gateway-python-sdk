from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.vpc_link_status import VpcLinkStatusOrStr
from .enums.vpc_link_version import VpcLinkVersionOrStr


class ApigatewayVpcLink(SdkBaseModel):
    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The timestamp when the VPC link was created."""

    name: str = Field(alias="Name")
    """The name of the VPC link."""

    security_group_ids: list[str] = Field(alias="SecurityGroupIds")
    """A list of security group IDs for the VPC link."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """A list of subnet IDs to include in the VPC link."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags for the VPC link."""

    vpc_link_id: str = Field(alias="VpcLinkId")
    """The ID of the VPC link."""

    vpc_link_status: Optional[VpcLinkStatusOrStr] = Field(default=UNSET, alias="VpcLinkStatus")
    """The status of the VPC link."""

    vpc_link_status_message: Optional[str] = Field(default=UNSET, alias="VpcLinkStatusMessage")
    """A message summarizing the cause of the status of the VPC link."""

    vpc_link_version: Optional[VpcLinkVersionOrStr] = Field(default=UNSET, alias="VpcLinkVersion")
    """The version of the VPC link."""


class ApigatewayVpcLinkDict(TypedDict):
    created_date: NotRequired[RFC3339DateTime]
    name: str
    security_group_ids: list[str]
    subnet_ids: list[str]
    tags: NotRequired[dict[str, str]]
    vpc_link_id: str
    vpc_link_status: NotRequired[VpcLinkStatusOrStr]
    vpc_link_status_message: NotRequired[str]
    vpc_link_version: NotRequired[VpcLinkVersionOrStr]
