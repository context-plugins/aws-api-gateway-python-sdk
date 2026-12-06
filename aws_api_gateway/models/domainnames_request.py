from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint_configuration import EndpointConfiguration, EndpointConfigurationDict
from .enums.endpoint_access_mode_domainnames_request import EndpointAccessModeDomainnamesRequestOrStr
from .enums.routing_mode_basepathmappingonly import RoutingModeBasepathmappingonlyOrStr
from .enums.security_policy_security_policy_tls1313202509 import SecurityPolicySecurityPolicyTls1313202509OrStr
from .mutual_tls_authentication_input import MutualTlsAuthenticationInput, MutualTlsAuthenticationInputDict


class DomainnamesRequest(SdkBaseModel):
    domain_name: str = Field(alias="domainName")
    """The name of the DomainName resource."""

    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    """The user-friendly name of the certificate that will be used by edge-optimized endpoint or private endpoint for
    this domain name."""

    certificate_body: Optional[str] = Field(default=UNSET, alias="certificateBody")
    """[Deprecated] The body of the server certificate that will be used by edge-optimized endpoint or private endpoint
    for this domain name provided by your certificate authority."""

    certificate_private_key: Optional[str] = Field(default=UNSET, alias="certificatePrivateKey")
    """[Deprecated] Your edge-optimized endpoint's domain name certificate's private key."""

    certificate_chain: Optional[str] = Field(default=UNSET, alias="certificateChain")
    """[Deprecated] The intermediate certificates and optionally the root certificate, one after the other without any
    blank lines, used by an edge-optimized endpoint for this domain name. If you include the root certificate, your
    certificate chain must start with intermediate certificates and end with the root certificate. Use the intermediate
    certificates that were provided by your certificate authority. Do not include any intermediaries that are not in the
    chain of trust path."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The reference to an Amazon Web Services-managed certificate that will be used by edge-optimized endpoint or
    private endpoint for this domain name. Certificate Manager is the only supported source."""

    regional_certificate_name: Optional[str] = Field(default=UNSET, alias="regionalCertificateName")
    """The user-friendly name of the certificate that will be used by regional endpoint for this domain name."""

    regional_certificate_arn: Optional[str] = Field(default=UNSET, alias="regionalCertificateArn")
    """The reference to an Amazon Web Services-managed certificate that will be used by regional endpoint for this
    domain name. Certificate Manager is the only supported source."""

    endpoint_configuration: Optional[EndpointConfiguration] = Field(default=UNSET, alias="endpointConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """The key-value map of strings. The valid character set is [a-zA-Z+-=._:/]. The tag key can be up to 128 characters
    and must not start with aws:. The tag value can be up to 256 characters."""

    security_policy: Optional[SecurityPolicySecurityPolicyTls1313202509OrStr] = Field(
        default=UNSET, alias="securityPolicy"
    )
    """The Transport Layer Security (TLS) version + cipher suite for this DomainName."""

    endpoint_access_mode: Optional[EndpointAccessModeDomainnamesRequestOrStr] = Field(
        default=UNSET, alias="endpointAccessMode"
    )
    """The endpoint access mode of the DomainName. Only available for DomainNames that use security policies that start
    with SecurityPolicy_."""

    mutual_tls_authentication: Optional[MutualTlsAuthenticationInput] = Field(
        default=UNSET, alias="mutualTlsAuthentication"
    )
    ownership_verification_certificate_arn: Optional[str] = Field(
        default=UNSET, alias="ownershipVerificationCertificateArn"
    )
    """The ARN of the public certificate issued by ACM to validate ownership of your custom domain. Only required when
    configuring mutual TLS and using an ACM imported or private CA certificate ARN as the regionalCertificateArn."""

    policy: Optional[str] = UNSET
    """A stringified JSON policy document that applies to the execute-api service for this DomainName regardless of the
    caller and Method configuration. Supported only for private custom domain names."""

    routing_mode: Optional[RoutingModeBasepathmappingonlyOrStr] = Field(default=UNSET, alias="routingMode")
    """The routing mode for this domain name. The routing mode determines how API Gateway sends traffic from your custom
    domain name to your private APIs."""


class DomainnamesRequestDict(TypedDict):
    domain_name: str
    certificate_name: NotRequired[str]
    certificate_body: NotRequired[str]
    certificate_private_key: NotRequired[str]
    certificate_chain: NotRequired[str]
    certificate_arn: NotRequired[str]
    regional_certificate_name: NotRequired[str]
    regional_certificate_arn: NotRequired[str]
    endpoint_configuration: NotRequired[EndpointConfigurationDict]
    tags: NotRequired[dict[str, str]]
    security_policy: NotRequired[SecurityPolicySecurityPolicyTls1313202509OrStr]
    endpoint_access_mode: NotRequired[EndpointAccessModeDomainnamesRequestOrStr]
    mutual_tls_authentication: NotRequired[MutualTlsAuthenticationInputDict]
    ownership_verification_certificate_arn: NotRequired[str]
    policy: NotRequired[str]
    routing_mode: NotRequired[RoutingModeBasepathmappingonlyOrStr]
