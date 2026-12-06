from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EndpointConfigurationResponse(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The ARN of the ACM certificate."""

    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The domain name."""

    portal_default_domain_name: str = Field(alias="PortalDefaultDomainName")
    """The portal default domain name. This domain name is generated and managed by API Gateway."""

    portal_domain_hosted_zone_id: str = Field(alias="PortalDomainHostedZoneId")
    """The portal domain hosted zone identifier."""


class EndpointConfigurationResponseDict(TypedDict):
    certificate_arn: NotRequired[str]
    domain_name: NotRequired[str]
    portal_default_domain_name: str
    portal_domain_hosted_zone_id: str
