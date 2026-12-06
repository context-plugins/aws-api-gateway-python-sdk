from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointAccessModeRestapisRequest(str, Enum):
    """The endpoint access mode of the RestApi. Only available for RestApis that use security policies that start with
    SecurityPolicy_."""

    BASIC = "BASIC"
    STRICT = "STRICT"

    __str__ = str.__str__


EndpointAccessModeRestapisRequestOrStr: TypeAlias = Annotated[
    EndpointAccessModeRestapisRequest | str, open_enum_validator(EndpointAccessModeRestapisRequest)
]
