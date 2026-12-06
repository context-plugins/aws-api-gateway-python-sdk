from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublishStatusUpdatePortalResponse(str, Enum):
    """The publishStatus."""

    PUBLISHED = "PUBLISHED"
    PUBLISH_IN_PROGRESS = "PUBLISH_IN_PROGRESS"
    PUBLISH_FAILED = "PUBLISH_FAILED"
    DISABLE_IN_PROGRESS = "DISABLE_IN_PROGRESS"
    DISABLE_FAILED = "DISABLE_FAILED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


PublishStatusUpdatePortalResponseOrStr: TypeAlias = Annotated[
    PublishStatusUpdatePortalResponse | str, open_enum_validator(PublishStatusUpdatePortalResponse)
]
