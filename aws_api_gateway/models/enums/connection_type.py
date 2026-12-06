from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionType(str, Enum):
    """The type of the network connection to the integration endpoint. Specify INTERNET for connections through the
    public routable internet or VPC_LINK for private connections between API Gateway and resources in a VPC. The default
    value is INTERNET."""

    INTERNET = "INTERNET"
    VPC_LINK = "VPC_LINK"

    __str__ = str.__str__


ConnectionTypeOrStr: TypeAlias = Annotated[ConnectionType | str, open_enum_validator(ConnectionType)]
