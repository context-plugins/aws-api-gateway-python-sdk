from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionTypeVariantBiczxf(str, Enum):
    """The type of the network connection to the integration endpoint. The valid value is INTERNET for connections
    through the public routable internet or VPC_LINK for private connections between API Gateway and a network load
    balancer in a VPC. The default value is INTERNET."""

    INTERNET = "INTERNET"
    VPC_LINK = "VPC_LINK"

    __str__ = str.__str__


ConnectionTypeVariantBiczxfOrStr: TypeAlias = Annotated[
    ConnectionTypeVariantBiczxf | str, open_enum_validator(ConnectionTypeVariantBiczxf)
]
