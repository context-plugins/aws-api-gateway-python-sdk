from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_stage import ApiStage, ApiStageDict
from .quota_settings import QuotaSettings, QuotaSettingsDict
from .throttle_settings import ThrottleSettings, ThrottleSettingsDict


class UsageplansRequest(SdkBaseModel):
    name: str
    """The name of the usage plan."""

    description: Optional[str] = UNSET
    """The description of the usage plan."""

    api_stages: Optional[list[ApiStage]] = Field(default=UNSET, alias="apiStages")
    """The associated API stages of the usage plan."""

    throttle: Optional[ThrottleSettings] = UNSET
    quota: Optional[QuotaSettings] = UNSET
    tags: Optional[dict[str, str]] = UNSET
    """The key-value map of strings. The valid character set is [a-zA-Z+-=._:/]. The tag key can be up to 128 characters
    and must not start with aws:. The tag value can be up to 256 characters."""


class UsageplansRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    api_stages: NotRequired[list[ApiStageDict]]
    throttle: NotRequired[ThrottleSettingsDict]
    quota: NotRequired[QuotaSettingsDict]
    tags: NotRequired[dict[str, str]]
