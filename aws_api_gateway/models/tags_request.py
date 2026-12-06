from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """The key-value map of strings. The valid character set is [a-zA-Z+-=._:/]. The tag key can be up to 128 characters
    and must not start with aws:. The tag value can be up to 256 characters."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
