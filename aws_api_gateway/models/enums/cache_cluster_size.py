from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CacheClusterSize(str, Enum):
    """The stage's cache capacity in GB. For more information about choosing a cache size, see Enabling API caching to
    enhance responsiveness."""

    _0_5 = "0.5"
    _1_6 = "1.6"
    _6_1 = "6.1"
    _13_5 = "13.5"
    _28_4 = "28.4"
    _58_2 = "58.2"
    _118 = "118"
    _237 = "237"

    __str__ = str.__str__


CacheClusterSizeOrStr: TypeAlias = Annotated[CacheClusterSize | str, open_enum_validator(CacheClusterSize)]
