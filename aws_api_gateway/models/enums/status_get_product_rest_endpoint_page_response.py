from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetProductRestEndpointPageResponse(str, Enum):
    """The status of the product REST endpoint page."""

    AVAILABLE = "AVAILABLE"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusGetProductRestEndpointPageResponseOrStr: TypeAlias = Annotated[
    StatusGetProductRestEndpointPageResponse | str, open_enum_validator(StatusGetProductRestEndpointPageResponse)
]
