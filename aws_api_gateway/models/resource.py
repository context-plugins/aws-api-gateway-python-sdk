from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .method import Method, MethodDict


class Resource(SdkBaseModel):
    id: Optional[str] = UNSET
    """The resource's identifier."""

    parent_id: Optional[str] = Field(default=UNSET, alias="parentId")
    """The parent resource's identifier."""

    path_part: Optional[str] = Field(default=UNSET, alias="pathPart")
    """The last path segment for this resource."""

    path: Optional[str] = UNSET
    """The full path for this resource."""

    resource_methods: Optional[dict[str, Method]] = Field(default=UNSET, alias="resourceMethods")
    """Gets an API resource's method of a given HTTP verb."""


class ResourceDict(TypedDict):
    id: NotRequired[str]
    parent_id: NotRequired[str]
    path_part: NotRequired[str]
    path: NotRequired[str]
    resource_methods: NotRequired[dict[str, MethodDict]]
