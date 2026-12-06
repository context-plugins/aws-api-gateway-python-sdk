from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeEndpointConfiguration(str, Enum):
    """The IP address types that can invoke an API (RestApi) or a DomainName. Use ipv4 to allow only IPv4 addresses to
    invoke an API or DomainName, or use dualstack to allow both IPv4 and IPv6 addresses to invoke an API or a
    DomainName. For the PRIVATE endpoint type, only dualstack is supported."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"

    __str__ = str.__str__


IpAddressTypeEndpointConfigurationOrStr: TypeAlias = Annotated[
    IpAddressTypeEndpointConfiguration | str, open_enum_validator(IpAddressTypeEndpointConfiguration)
]
