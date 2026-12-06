from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocationStatus(str, Enum):
    DOCUMENTED = "DOCUMENTED"
    UNDOCUMENTED = "UNDOCUMENTED"

    __str__ = str.__str__


LocationStatusOrStr: TypeAlias = Annotated[LocationStatus | str, open_enum_validator(LocationStatus)]
