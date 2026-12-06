from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiStatus(str, Enum):
    """The ApiStatus of the RestApi."""

    UPDATING = "UPDATING"
    AVAILABLE = "AVAILABLE"
    PENDING = "PENDING"
    FAILED = "FAILED"

    __str__ = str.__str__


ApiStatusOrStr: TypeAlias = Annotated[ApiStatus | str, open_enum_validator(ApiStatus)]
