from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointAccessMode(str, Enum):
    """The endpoint access mode of the DomainName."""

    BASIC = "BASIC"
    STRICT = "STRICT"

    __str__ = str.__str__


EndpointAccessModeOrStr: TypeAlias = Annotated[EndpointAccessMode | str, open_enum_validator(EndpointAccessMode)]
