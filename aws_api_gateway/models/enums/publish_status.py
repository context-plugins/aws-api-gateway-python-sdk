from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublishStatus(str, Enum):
    """The current publishing status of the portal."""

    PUBLISHED = "PUBLISHED"
    PUBLISH_IN_PROGRESS = "PUBLISH_IN_PROGRESS"
    PUBLISH_FAILED = "PUBLISH_FAILED"
    DISABLE_IN_PROGRESS = "DISABLE_IN_PROGRESS"
    DISABLE_FAILED = "DISABLE_FAILED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


PublishStatusOrStr: TypeAlias = Annotated[PublishStatus | str, open_enum_validator(PublishStatus)]
