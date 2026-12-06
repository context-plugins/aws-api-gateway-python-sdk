from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcLinkVersion(str, Enum):
    """The version of the VPC link."""

    V2 = "V2"

    __str__ = str.__str__


VpcLinkVersionOrStr: TypeAlias = Annotated[VpcLinkVersion | str, open_enum_validator(VpcLinkVersion)]
