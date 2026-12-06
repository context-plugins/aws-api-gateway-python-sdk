from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .throttle_settings import ThrottleSettings, ThrottleSettingsDict


class ApiStage(SdkBaseModel):
    api_id: Optional[str] = Field(default=UNSET, alias="apiId")
    """API Id of the associated API stage in a usage plan."""

    stage: Optional[str] = UNSET
    """API stage name of the associated API stage in a usage plan."""

    throttle: Optional[dict[str, ThrottleSettings]] = UNSET
    """Map containing method level throttling information for API stage in a usage plan."""


class ApiStageDict(TypedDict):
    api_id: NotRequired[str]
    stage: NotRequired[str]
    throttle: NotRequired[dict[str, ThrottleSettingsDict]]
