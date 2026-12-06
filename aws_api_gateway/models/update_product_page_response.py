from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .display_content import DisplayContent, DisplayContentDict


class UpdateProductPageResponse(SdkBaseModel):
    display_content: Optional[DisplayContent] = Field(default=UNSET, alias="DisplayContent")
    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The timestamp when the product page was last modified."""

    product_page_arn: Optional[str] = Field(default=UNSET, alias="ProductPageArn")
    """The ARN of the product page."""

    product_page_id: Optional[str] = Field(default=UNSET, alias="ProductPageId")
    """The product page identifier."""


class UpdateProductPageResponseDict(TypedDict):
    display_content: NotRequired[DisplayContentDict]
    last_modified: NotRequired[RFC3339DateTime]
    product_page_arn: NotRequired[str]
    product_page_id: NotRequired[str]
