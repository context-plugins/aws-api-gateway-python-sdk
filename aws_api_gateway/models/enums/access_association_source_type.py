from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccessAssociationSourceType(str, Enum):
    """The type of the domain name access association source."""

    VPCE = "VPCE"

    __str__ = str.__str__


AccessAssociationSourceTypeOrStr: TypeAlias = Annotated[
    AccessAssociationSourceType | str, open_enum_validator(AccessAssociationSourceType)
]
