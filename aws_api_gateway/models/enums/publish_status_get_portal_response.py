from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublishStatusGetPortalResponse(str, Enum):
    """The publish status of a portal."""

    PUBLISHED = "PUBLISHED"
    PUBLISH_IN_PROGRESS = "PUBLISH_IN_PROGRESS"
    PUBLISH_FAILED = "PUBLISH_FAILED"
    DISABLE_IN_PROGRESS = "DISABLE_IN_PROGRESS"
    DISABLE_FAILED = "DISABLE_FAILED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


PublishStatusGetPortalResponseOrStr: TypeAlias = Annotated[
    PublishStatusGetPortalResponse | str, open_enum_validator(PublishStatusGetPortalResponse)
]
