from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_stage import ApiStage, ApiStageDict
from .quota_settings import QuotaSettings, QuotaSettingsDict
from .throttle_settings import ThrottleSettings, ThrottleSettingsDict


class UsagePlan(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of a UsagePlan resource."""

    name: Optional[str] = UNSET
    """The name of a usage plan."""

    description: Optional[str] = UNSET
    """The description of a usage plan."""

    api_stages: Optional[list[ApiStage]] = Field(default=UNSET, alias="apiStages")
    """The associated API stages of a usage plan."""

    throttle: Optional[ThrottleSettings] = UNSET
    quota: Optional[QuotaSettings] = UNSET
    product_code: Optional[str] = Field(default=UNSET, alias="productCode")
    """The Amazon Web Services Marketplace product identifier to associate with the usage plan as a SaaS product on the
    Amazon Web Services Marketplace."""

    tags: Optional[dict[str, str]] = UNSET
    """The collection of tags. Each tag element is associated with a given resource."""


class UsagePlanDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    api_stages: NotRequired[list[ApiStageDict]]
    throttle: NotRequired[ThrottleSettingsDict]
    quota: NotRequired[QuotaSettingsDict]
    product_code: NotRequired[str]
    tags: NotRequired[dict[str, str]]
