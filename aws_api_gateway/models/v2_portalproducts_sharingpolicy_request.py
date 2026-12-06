from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V2PortalproductsSharingpolicyRequest(SdkBaseModel):
    policy_document: str = Field(alias="PolicyDocument")
    """The product sharing policy."""


class V2PortalproductsSharingpolicyRequestDict(TypedDict):
    policy_document: str
