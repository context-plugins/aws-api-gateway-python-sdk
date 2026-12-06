from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.domain_name_status import DomainNameStatusOrStr
from .enums.endpoint_type import EndpointTypeOrStr
from .enums.ip_address_type_amazon_api_gateway_domain_names_api import IpAddressTypeAmazonApiGatewayDomainNamesApiOrStr
from .enums.security_policy import SecurityPolicyOrStr


class DomainNameConfiguration(SdkBaseModel):
    api_gateway_domain_name: Optional[str] = Field(default=UNSET, alias="ApiGatewayDomainName")
    """A domain name for the API."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """An AWS-managed certificate that will be used by the edge-optimized endpoint for this domain name. AWS Certificate
    Manager is the only supported source."""

    certificate_name: Optional[str] = Field(default=UNSET, alias="CertificateName")
    """The user-friendly name of the certificate that will be used by the edge-optimized endpoint for this domain
    name."""

    certificate_upload_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CertificateUploadDate")
    """The timestamp when the certificate that was used by edge-optimized endpoint for this domain name was uploaded."""

    domain_name_status: Optional[DomainNameStatusOrStr] = Field(default=UNSET, alias="DomainNameStatus")
    """The status of the domain name migration. The valid values are AVAILABLE, UPDATING, PENDING_CERTIFICATE_REIMPORT,
    and PENDING_OWNERSHIP_VERIFICATION. If the status is UPDATING, the domain cannot be modified further until the
    existing operation is complete. If it is AVAILABLE, the domain can be updated."""

    domain_name_status_message: Optional[str] = Field(default=UNSET, alias="DomainNameStatusMessage")
    """An optional text message containing detailed information about status of the domain name migration."""

    endpoint_type: Optional[EndpointTypeOrStr] = Field(default=UNSET, alias="EndpointType")
    """The endpoint type."""

    hosted_zone_id: Optional[str] = Field(default=UNSET, alias="HostedZoneId")
    """The Amazon Route 53 Hosted Zone ID of the endpoint."""

    ip_address_type: Optional[IpAddressTypeAmazonApiGatewayDomainNamesApiOrStr] = Field(
        default=UNSET, alias="IpAddressType"
    )
    """The IP address types that can invoke the domain name. Use ipv4 to allow only IPv4 addresses to invoke your domain
    name, or use dualstack to allow both IPv4 and IPv6 addresses to invoke your domain name."""

    security_policy: Optional[SecurityPolicyOrStr] = Field(default=UNSET, alias="SecurityPolicy")
    """The Transport Layer Security (TLS) version of the security policy for this domain name. The valid values are
    TLS_1_0 and TLS_1_2."""

    ownership_verification_certificate_arn: Optional[str] = Field(
        default=UNSET, alias="OwnershipVerificationCertificateArn"
    )
    """The ARN of the public certificate issued by ACM to validate ownership of your custom domain. Only required when
    configuring mutual TLS and using an ACM imported or private CA certificate ARN as the regionalCertificateArn"""


class DomainNameConfigurationDict(TypedDict):
    api_gateway_domain_name: NotRequired[str]
    certificate_arn: NotRequired[str]
    certificate_name: NotRequired[str]
    certificate_upload_date: NotRequired[RFC3339DateTime]
    domain_name_status: NotRequired[DomainNameStatusOrStr]
    domain_name_status_message: NotRequired[str]
    endpoint_type: NotRequired[EndpointTypeOrStr]
    hosted_zone_id: NotRequired[str]
    ip_address_type: NotRequired[IpAddressTypeAmazonApiGatewayDomainNamesApiOrStr]
    security_policy: NotRequired[SecurityPolicyOrStr]
    ownership_verification_certificate_arn: NotRequired[str]
