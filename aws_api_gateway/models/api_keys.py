from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_key import ApiKey, ApiKeyDict


class ApiKeys(SdkBaseModel):
    warnings: Optional[list[str]] = UNSET
    """A list of warning messages logged during the import of API keys when the failOnWarnings option is set to true."""

    items: Optional[list[ApiKey]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class ApiKeysDict(TypedDict):
    warnings: NotRequired[list[str]]
    items: NotRequired[list[ApiKeyDict]]
    position: NotRequired[str]
