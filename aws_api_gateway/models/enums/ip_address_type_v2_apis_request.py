from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeV2ApisRequest(str, Enum):
    """The IP address types that can invoke your API or domain name."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"

    __str__ = str.__str__


IpAddressTypeV2ApisRequestOrStr: TypeAlias = Annotated[
    IpAddressTypeV2ApisRequest | str, open_enum_validator(IpAddressTypeV2ApisRequest)
]
