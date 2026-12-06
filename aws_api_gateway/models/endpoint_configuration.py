from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type_endpoint_configuration import IpAddressTypeEndpointConfigurationOrStr
from .enums.type_amazon_api_gateway_domain_names_api import TypeAmazonApiGatewayDomainNamesApiOrStr


class EndpointConfiguration(SdkBaseModel):
    types: Optional[list[TypeAmazonApiGatewayDomainNamesApiOrStr]] = UNSET
    """A list of endpoint types of an API (RestApi) or its custom domain name (DomainName). For an edge-optimized API
    and its custom domain name, the endpoint type is "EDGE". For a regional API and its custom domain name, the endpoint
    type is REGIONAL. For a private API, the endpoint type is PRIVATE."""

    ip_address_type: Optional[IpAddressTypeEndpointConfigurationOrStr] = Field(default=UNSET, alias="ipAddressType")
    """The IP address types that can invoke an API (RestApi) or a DomainName. Use ipv4 to allow only IPv4 addresses to
    invoke an API or DomainName, or use dualstack to allow both IPv4 and IPv6 addresses to invoke an API or a
    DomainName. For the PRIVATE endpoint type, only dualstack is supported."""

    vpc_endpoint_ids: Optional[list[str]] = Field(default=UNSET, alias="vpcEndpointIds")
    """A list of VpcEndpointIds of an API (RestApi) against which to create Route53 ALIASes. It is only supported for
    PRIVATE endpoint type."""


class EndpointConfigurationDict(TypedDict):
    types: NotRequired[list[TypeAmazonApiGatewayDomainNamesApiOrStr]]
    ip_address_type: NotRequired[IpAddressTypeEndpointConfigurationOrStr]
    vpc_endpoint_ids: NotRequired[list[str]]
