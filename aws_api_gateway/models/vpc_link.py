from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_api_gateway_vpclinks_api import StatusAmazonApiGatewayVpclinksApiOrStr


class VpcLink(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of the VpcLink. It is used in an Integration to reference this VpcLink."""

    name: Optional[str] = UNSET
    """The name used to label and identify the VPC link."""

    description: Optional[str] = UNSET
    """The description of the VPC link."""

    target_arns: Optional[list[str]] = Field(default=UNSET, alias="targetArns")
    """The ARN of the network load balancer of the VPC targeted by the VPC link. The network load balancer must be owned
    by the same Amazon Web Services account of the API owner."""

    status: Optional[StatusAmazonApiGatewayVpclinksApiOrStr] = UNSET
    """The status of the VPC link. The valid values are AVAILABLE, PENDING, DELETING, or FAILED. Deploying an API will
    wait if the status is PENDING and will fail if the status is DELETING."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """A description about the VPC link status."""

    tags: Optional[dict[str, str]] = UNSET
    """The collection of tags. Each tag element is associated with a given resource."""


class VpcLinkDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    target_arns: NotRequired[list[str]]
    status: NotRequired[StatusAmazonApiGatewayVpclinksApiOrStr]
    status_message: NotRequired[str]
    tags: NotRequired[dict[str, str]]
