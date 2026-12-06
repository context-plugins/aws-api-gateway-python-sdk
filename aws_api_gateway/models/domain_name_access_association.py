from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.access_association_source_type import AccessAssociationSourceTypeOrStr


class DomainNameAccessAssociation(SdkBaseModel):
    domain_name_access_association_arn: Optional[str] = Field(default=UNSET, alias="domainNameAccessAssociationArn")
    """The ARN of the domain name access association resource."""

    domain_name_arn: Optional[str] = Field(default=UNSET, alias="domainNameArn")
    """The ARN of the domain name."""

    access_association_source_type: Optional[AccessAssociationSourceTypeOrStr] = Field(
        default=UNSET, alias="accessAssociationSourceType"
    )
    """The type of the domain name access association source."""

    access_association_source: Optional[str] = Field(default=UNSET, alias="accessAssociationSource")
    """The ARN of the domain name access association source. For a VPCE, the ARN must be a VPC endpoint."""

    tags: Optional[dict[str, str]] = UNSET
    """The collection of tags. Each tag element is associated with a given resource."""


class DomainNameAccessAssociationDict(TypedDict):
    domain_name_access_association_arn: NotRequired[str]
    domain_name_arn: NotRequired[str]
    access_association_source_type: NotRequired[AccessAssociationSourceTypeOrStr]
    access_association_source: NotRequired[str]
    tags: NotRequired[dict[str, str]]
