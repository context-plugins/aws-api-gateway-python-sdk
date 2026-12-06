from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TryItStateVariantZjnfjd(str, Enum):
    """The try it state of a product REST endpoint page."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


TryItStateVariantZjnfjdOrStr: TypeAlias = Annotated[
    TryItStateVariantZjnfjd | str, open_enum_validator(TryItStateVariantZjnfjd)
]
