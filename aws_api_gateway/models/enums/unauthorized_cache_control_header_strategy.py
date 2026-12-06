from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnauthorizedCacheControlHeaderStrategy(str, Enum):
    """Specifies how to handle unauthorized requests for cache invalidation."""

    FAIL_WITH_403 = "FAIL_WITH_403"
    SUCCEED_WITH_RESPONSE_HEADER = "SUCCEED_WITH_RESPONSE_HEADER"
    SUCCEED_WITHOUT_RESPONSE_HEADER = "SUCCEED_WITHOUT_RESPONSE_HEADER"

    __str__ = str.__str__


UnauthorizedCacheControlHeaderStrategyOrStr: TypeAlias = Annotated[
    UnauthorizedCacheControlHeaderStrategy | str, open_enum_validator(UnauthorizedCacheControlHeaderStrategy)
]
