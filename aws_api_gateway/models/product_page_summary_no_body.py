from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ProductPageSummaryNoBody(SdkBaseModel):
    last_modified: RFC3339DateTime = Field(alias="LastModified")
    """The timestamp when the product page was last modified."""

    page_title: str = Field(alias="PageTitle")
    """The page title."""

    product_page_arn: str = Field(alias="ProductPageArn")
    """The ARN of the product page."""

    product_page_id: str = Field(alias="ProductPageId")
    """The product page identifier."""


class ProductPageSummaryNoBodyDict(TypedDict):
    last_modified: RFC3339DateTime
    page_title: str
    product_page_arn: str
    product_page_id: str
