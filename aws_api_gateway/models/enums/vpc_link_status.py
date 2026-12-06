from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcLinkStatus(str, Enum):
    """The status of the VPC link."""

    PENDING = "PENDING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    FAILED = "FAILED"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


VpcLinkStatusOrStr: TypeAlias = Annotated[VpcLinkStatus | str, open_enum_validator(VpcLinkStatus)]
