from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CacheClusterStatus(str, Enum):
    """The status of the cache cluster for the stage, if enabled."""

    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    AVAILABLE = "AVAILABLE"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    NOT_AVAILABLE = "NOT_AVAILABLE"
    FLUSH_IN_PROGRESS = "FLUSH_IN_PROGRESS"

    __str__ = str.__str__


CacheClusterStatusOrStr: TypeAlias = Annotated[CacheClusterStatus | str, open_enum_validator(CacheClusterStatus)]
