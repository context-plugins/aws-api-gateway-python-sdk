from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .endpoint_configuration import EndpointConfiguration, EndpointConfigurationDict
from .enums.domain_name_status_domain_name import DomainNameStatusDomainNameOrStr
from .enums.endpoint_access_mode import EndpointAccessModeOrStr
from .enums.routing_mode_basepathmappingonly import RoutingModeBasepathmappingonlyOrStr
from .enums.security_policy_security_policy_tls1313202509 import SecurityPolicySecurityPolicyTls1313202509OrStr
from .mutual_tls_authentication import MutualTlsAuthentication, MutualTlsAuthenticationDict


class DomainName(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The custom domain name as an API host name, for example, my-api.example.com."""

    domain_name_id: Optional[str] = Field(default=UNSET, alias="domainNameId")
    """The identifier for the domain name resource. Supported only for private custom domain names."""

    domain_name_arn: Optional[str] = Field(default=UNSET, alias="domainNameArn")
    """The ARN of the domain name."""

    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    """The name of the certificate that will be used by edge-optimized endpoint or private endpoint for this domain
    name."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The reference to an Amazon Web Services-managed certificate that will be used by edge-optimized endpoint or
    private endpoint for this domain name. Certificate Manager is the only supported source."""

    certificate_upload_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="certificateUploadDate")
    """The timestamp when the certificate that was used by edge-optimized endpoint or private endpoint for this domain
    name was uploaded."""

    regional_domain_name: Optional[str] = Field(default=UNSET, alias="regionalDomainName")
    """The domain name associated with the regional endpoint for this custom domain name. You set up this association by
    adding a DNS record that points the custom domain name to this regional domain name. The regional domain name is
    returned by API Gateway when you create a regional endpoint."""

    regional_hosted_zone_id: Optional[str] = Field(default=UNSET, alias="regionalHostedZoneId")
    """The region-specific Amazon Route 53 Hosted Zone ID of the regional endpoint. For more information, see Set up a
    Regional Custom Domain Name and AWS Regions and Endpoints for API Gateway."""

    regional_certificate_name: Optional[str] = Field(default=UNSET, alias="regionalCertificateName")
    """The name of the certificate that will be used for validating the regional domain name."""

    regional_certificate_arn: Optional[str] = Field(default=UNSET, alias="regionalCertificateArn")
    """The reference to an Amazon Web Services-managed certificate that will be used for validating the regional domain
    name. Certificate Manager is the only supported source."""

    distribution_domain_name: Optional[str] = Field(default=UNSET, alias="distributionDomainName")
    """The domain name of the Amazon CloudFront distribution associated with this custom domain name for an
    edge-optimized endpoint. You set up this association when adding a DNS record pointing the custom domain name to
    this distribution name. For more information about CloudFront distributions, see the Amazon CloudFront
    documentation."""

    distribution_hosted_zone_id: Optional[str] = Field(default=UNSET, alias="distributionHostedZoneId")
    """The region-agnostic Amazon Route 53 Hosted Zone ID of the edge-optimized endpoint. The valid value is
    Z2FDTNDATAQYW2 for all the regions. For more information, see Set up a Regional Custom Domain Name and AWS Regions
    and Endpoints for API Gateway."""

    endpoint_configuration: Optional[EndpointConfiguration] = Field(default=UNSET, alias="endpointConfiguration")
    domain_name_status: Optional[DomainNameStatusDomainNameOrStr] = Field(default=UNSET, alias="domainNameStatus")
    """The status of the DomainName migration. The valid values are AVAILABLE and UPDATING. If the status is UPDATING,
    the domain cannot be modified further until the existing operation is complete. If it is AVAILABLE, the domain can
    be updated."""

    domain_name_status_message: Optional[str] = Field(default=UNSET, alias="domainNameStatusMessage")
    """An optional text message containing detailed information about status of the DomainName migration."""

    security_policy: Optional[SecurityPolicySecurityPolicyTls1313202509OrStr] = Field(
        default=UNSET, alias="securityPolicy"
    )
    """The Transport Layer Security (TLS) version + cipher suite for this DomainName."""

    endpoint_access_mode: Optional[EndpointAccessModeOrStr] = Field(default=UNSET, alias="endpointAccessMode")
    """The endpoint access mode of the DomainName."""

    tags: Optional[dict[str, str]] = UNSET
    """The collection of tags. Each tag element is associated with a given resource."""

    mutual_tls_authentication: Optional[MutualTlsAuthentication] = Field(default=UNSET, alias="mutualTlsAuthentication")
    ownership_verification_certificate_arn: Optional[str] = Field(
        default=UNSET, alias="ownershipVerificationCertificateArn"
    )
    """The ARN of the public certificate issued by ACM to validate ownership of your custom domain. Only required when
    configuring mutual TLS and using an ACM imported or private CA certificate ARN as the regionalCertificateArn."""

    management_policy: Optional[str] = Field(default=UNSET, alias="managementPolicy")
    """A stringified JSON policy document that applies to the API Gateway Management service for this DomainName. This
    policy document controls access for access association sources to create domain name access associations with this
    DomainName. Supported only for private custom domain names."""

    policy: Optional[str] = UNSET
    """A stringified JSON policy document that applies to the execute-api service for this DomainName regardless of the
    caller and Method configuration. Supported only for private custom domain names."""

    routing_mode: Optional[RoutingModeBasepathmappingonlyOrStr] = Field(default=UNSET, alias="routingMode")
    """The routing mode for this domain name. The routing mode determines how API Gateway sends traffic from your custom
    domain name to your private APIs."""


class DomainNameDict(TypedDict):
    domain_name: NotRequired[str]
    domain_name_id: NotRequired[str]
    domain_name_arn: NotRequired[str]
    certificate_name: NotRequired[str]
    certificate_arn: NotRequired[str]
    certificate_upload_date: NotRequired[RFC3339DateTime]
    regional_domain_name: NotRequired[str]
    regional_hosted_zone_id: NotRequired[str]
    regional_certificate_name: NotRequired[str]
    regional_certificate_arn: NotRequired[str]
    distribution_domain_name: NotRequired[str]
    distribution_hosted_zone_id: NotRequired[str]
    endpoint_configuration: NotRequired[EndpointConfigurationDict]
    domain_name_status: NotRequired[DomainNameStatusDomainNameOrStr]
    domain_name_status_message: NotRequired[str]
    security_policy: NotRequired[SecurityPolicySecurityPolicyTls1313202509OrStr]
    endpoint_access_mode: NotRequired[EndpointAccessModeOrStr]
    tags: NotRequired[dict[str, str]]
    mutual_tls_authentication: NotRequired[MutualTlsAuthenticationDict]
    ownership_verification_certificate_arn: NotRequired[str]
    management_policy: NotRequired[str]
    policy: NotRequired[str]
    routing_mode: NotRequired[RoutingModeBasepathmappingonlyOrStr]
