from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResponseTransferMode(str, Enum):
    """The response transfer mode of the integration."""

    BUFFERED = "BUFFERED"
    STREAM = "STREAM"

    __str__ = str.__str__


ResponseTransferModeOrStr: TypeAlias = Annotated[ResponseTransferMode | str, open_enum_validator(ResponseTransferMode)]
