from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpclinksRequest(SdkBaseModel):
    name: str
    """The name used to label and identify the VPC link."""

    description: Optional[str] = UNSET
    """The description of the VPC link."""

    target_arns: list[str] = Field(alias="targetArns")
    """The ARN of the network load balancer of the VPC targeted by the VPC link. The network load balancer must be owned
    by the same Amazon Web Services account of the API owner."""

    tags: Optional[dict[str, str]] = UNSET
    """The key-value map of strings. The valid character set is [a-zA-Z+-=._:/]. The tag key can be up to 128 characters
    and must not start with aws:. The tag value can be up to 256 characters."""


class VpclinksRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    target_arns: list[str]
    tags: NotRequired[dict[str, str]]
