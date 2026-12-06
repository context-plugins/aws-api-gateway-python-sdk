from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressType(str, Enum):
    """The IP address types that can invoke the API."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"

    __str__ = str.__str__


IpAddressTypeOrStr: TypeAlias = Annotated[IpAddressType | str, open_enum_validator(IpAddressType)]
