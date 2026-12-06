from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PublishStatusPortalSummary(str, Enum):
    """The publish status."""

    PUBLISHED = "PUBLISHED"
    PUBLISH_IN_PROGRESS = "PUBLISH_IN_PROGRESS"
    PUBLISH_FAILED = "PUBLISH_FAILED"
    DISABLE_IN_PROGRESS = "DISABLE_IN_PROGRESS"
    DISABLE_FAILED = "DISABLE_FAILED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


PublishStatusPortalSummaryOrStr: TypeAlias = Annotated[
    PublishStatusPortalSummary | str, open_enum_validator(PublishStatusPortalSummary)
]
