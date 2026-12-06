from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .display_order import DisplayOrder, DisplayOrderDict


class CreatePortalProductResponse(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the portal product."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name for the portal product."""

    display_order: Optional[DisplayOrder] = Field(default=UNSET, alias="DisplayOrder")
    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The timestamp when the portal product was last modified."""

    portal_product_arn: Optional[str] = Field(default=UNSET, alias="PortalProductArn")
    """The ARN of the portal product."""

    portal_product_id: Optional[str] = Field(default=UNSET, alias="PortalProductId")
    """The portal product identifier."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags. Each tag element is associated with a given resource."""


class CreatePortalProductResponseDict(TypedDict):
    description: NotRequired[str]
    display_name: NotRequired[str]
    display_order: NotRequired[DisplayOrderDict]
    last_modified: NotRequired[RFC3339DateTime]
    portal_product_arn: NotRequired[str]
    portal_product_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
