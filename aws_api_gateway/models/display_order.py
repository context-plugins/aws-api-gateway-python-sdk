from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .section import Section, SectionDict


class DisplayOrder(SdkBaseModel):
    contents: Optional[list[Section]] = Field(default=UNSET, alias="Contents")
    """Represents a list of sections which include section name and list of product REST endpoints for a product."""

    overview_page_arn: Optional[str] = Field(default=UNSET, alias="OverviewPageArn")
    """The ARN of the overview page."""

    product_page_arns: Optional[list[str]] = Field(default=UNSET, alias="ProductPageArns")
    """The product page ARNs."""


class DisplayOrderDict(TypedDict):
    contents: NotRequired[list[SectionDict]]
    overview_page_arn: NotRequired[str]
    product_page_arns: NotRequired[list[str]]
