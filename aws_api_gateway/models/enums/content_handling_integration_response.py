from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContentHandlingIntegrationResponse(str, Enum):
    """Specifies how to handle response payload content type conversions. Supported values are CONVERT_TO_BINARY and
    CONVERT_TO_TEXT, with the following behaviors: If this property is not defined, the response payload will be passed
    through from the integration response to the method response without modification."""

    CONVERT_TO_BINARY = "CONVERT_TO_BINARY"
    CONVERT_TO_TEXT = "CONVERT_TO_TEXT"

    __str__ = str.__str__


ContentHandlingIntegrationResponseOrStr: TypeAlias = Annotated[
    ContentHandlingIntegrationResponse | str, open_enum_validator(ContentHandlingIntegrationResponse)
]
