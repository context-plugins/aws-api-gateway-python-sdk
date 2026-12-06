from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContentHandling(str, Enum):
    """Specifies how to handle request payload content type conversions. Supported values are CONVERT_TO_BINARY and
    CONVERT_TO_TEXT, with the following behaviors: If this property is not defined, the request payload will be passed
    through from the method request to integration request without modification, provided that the passthroughBehavior
    is configured to support payload pass-through."""

    CONVERT_TO_BINARY = "CONVERT_TO_BINARY"
    CONVERT_TO_TEXT = "CONVERT_TO_TEXT"

    __str__ = str.__str__


ContentHandlingOrStr: TypeAlias = Annotated[ContentHandling | str, open_enum_validator(ContentHandling)]
