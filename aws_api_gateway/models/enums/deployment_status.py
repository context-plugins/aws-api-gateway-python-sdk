from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentStatus(str, Enum):
    """The status of the deployment: PENDING, FAILED, or SUCCEEDED."""

    PENDING = "PENDING"
    FAILED = "FAILED"
    DEPLOYED = "DEPLOYED"

    __str__ = str.__str__


DeploymentStatusOrStr: TypeAlias = Annotated[DeploymentStatus | str, open_enum_validator(DeploymentStatus)]
