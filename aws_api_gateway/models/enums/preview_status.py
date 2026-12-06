from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PreviewStatus(str, Enum):
    """The status of the preview."""

    PREVIEW_IN_PROGRESS = "PREVIEW_IN_PROGRESS"
    PREVIEW_FAILED = "PREVIEW_FAILED"
    PREVIEW_READY = "PREVIEW_READY"

    __str__ = str.__str__


PreviewStatusOrStr: TypeAlias = Annotated[PreviewStatus | str, open_enum_validator(PreviewStatus)]
