from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainnameaccessassociationsRequest(SdkBaseModel):
    domain_name_arn: str = Field(alias="domainNameArn")
    """The ARN of the domain name."""

    access_association_source_type: Literal["VPCE"] = Field(default="VPCE", alias="accessAssociationSourceType")
    """The type of the domain name access association source."""

    access_association_source: str = Field(alias="accessAssociationSource")
    """The identifier of the domain name access association source. For a VPCE, the value is the VPC endpoint ID."""

    tags: Optional[dict[str, str]] = UNSET
    """The key-value map of strings. The valid character set is [a-zA-Z+-=._:/]. The tag key can be up to 128 characters
    and must not start with aws:. The tag value can be up to 256 characters."""


class DomainnameaccessassociationsRequestDict(TypedDict):
    domain_name_arn: str
    access_association_source_type: Literal["VPCE"]
    access_association_source: str
    tags: NotRequired[dict[str, str]]
