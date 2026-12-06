from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Section(SdkBaseModel):
    product_rest_endpoint_page_arns: list[str] = Field(alias="ProductRestEndpointPageArns")
    """The ARNs of the product REST endpoint pages in a portal product."""

    section_name: str = Field(alias="SectionName")
    """The section name."""


class SectionDict(TypedDict):
    product_rest_endpoint_page_arns: list[str]
    section_name: str
