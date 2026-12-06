from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointAccessModeDomainnamesRequest(str, Enum):
    """The endpoint access mode of the DomainName. Only available for DomainNames that use security policies that start
    with SecurityPolicy_."""

    BASIC = "BASIC"
    STRICT = "STRICT"

    __str__ = str.__str__


EndpointAccessModeDomainnamesRequestOrStr: TypeAlias = Annotated[
    EndpointAccessModeDomainnamesRequest | str, open_enum_validator(EndpointAccessModeDomainnamesRequest)
]
