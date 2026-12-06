from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TryItState(str, Enum):
    """The try it state."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


TryItStateOrStr: TypeAlias = Annotated[TryItState | str, open_enum_validator(TryItState)]
