from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Period(str, Enum):
    """The time period in which the limit applies. Valid values are "DAY", "WEEK" or "MONTH"."""

    DAY = "DAY"
    WEEK = "WEEK"
    MONTH = "MONTH"

    __str__ = str.__str__


PeriodOrStr: TypeAlias = Annotated[Period | str, open_enum_validator(Period)]
