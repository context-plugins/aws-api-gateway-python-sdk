from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeAmazonApiGatewayDomainNamesApi(str, Enum):
    """The IP address types that can invoke the domain name. Use ipv4 to allow only IPv4 addresses to invoke your domain
    name, or use dualstack to allow both IPv4 and IPv6 addresses to invoke your domain name."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"

    __str__ = str.__str__


IpAddressTypeAmazonApiGatewayDomainNamesApiOrStr: TypeAlias = Annotated[
    IpAddressTypeAmazonApiGatewayDomainNamesApi | str, open_enum_validator(IpAddressTypeAmazonApiGatewayDomainNamesApi)
]
