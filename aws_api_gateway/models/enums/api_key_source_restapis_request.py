from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiKeySourceRestapisRequest(str, Enum):
    """The source of the API key for metering requests according to a usage plan. Valid values are: HEADER to read the
    API key from the X-API-Key header of a request. AUTHORIZER to read the API key from the UsageIdentifierKey from a
    custom authorizer."""

    HEADER = "HEADER"
    AUTHORIZER = "AUTHORIZER"

    __str__ = str.__str__


ApiKeySourceRestapisRequestOrStr: TypeAlias = Annotated[
    ApiKeySourceRestapisRequest | str, open_enum_validator(ApiKeySourceRestapisRequest)
]
