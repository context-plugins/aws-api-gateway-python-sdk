from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointAccessModeAmazonApiGatewayRestApisApi(str, Enum):
    """The endpoint access mode of the RestApi."""

    BASIC = "BASIC"
    STRICT = "STRICT"

    __str__ = str.__str__


EndpointAccessModeAmazonApiGatewayRestApisApiOrStr: TypeAlias = Annotated[
    EndpointAccessModeAmazonApiGatewayRestApisApi | str,
    open_enum_validator(EndpointAccessModeAmazonApiGatewayRestApisApi),
]
