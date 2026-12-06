from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetPortalProductSharingPolicyResponse(SdkBaseModel):
    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The product sharing policy."""

    portal_product_id: Optional[str] = Field(default=UNSET, alias="PortalProductId")
    """The portal product identifier."""


class GetPortalProductSharingPolicyResponseDict(TypedDict):
    policy_document: NotRequired[str]
    portal_product_id: NotRequired[str]
