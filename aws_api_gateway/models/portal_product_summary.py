from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PortalProductSummary(SdkBaseModel):
    description: str = Field(alias="Description")
    """The description."""

    display_name: str = Field(alias="DisplayName")
    """The display name of a portal product."""

    last_modified: RFC3339DateTime = Field(alias="LastModified")
    """The timestamp when the portal product was last modified."""

    portal_product_arn: str = Field(alias="PortalProductArn")
    """The ARN of a portal product."""

    portal_product_id: str = Field(alias="PortalProductId")
    """The portal product identifier."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags. Each tag element is associated with a given resource."""


class PortalProductSummaryDict(TypedDict):
    description: str
    display_name: str
    last_modified: RFC3339DateTime
    portal_product_arn: str
    portal_product_id: str
    tags: NotRequired[dict[str, str]]
