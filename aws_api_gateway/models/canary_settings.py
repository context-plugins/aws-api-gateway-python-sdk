from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CanarySettings(SdkBaseModel):
    percent_traffic: Optional[float] = Field(default=UNSET, alias="percentTraffic")
    """The percent (0-100) of traffic diverted to a canary deployment."""

    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The ID of the canary deployment."""

    stage_variable_overrides: Optional[dict[str, str]] = Field(default=UNSET, alias="stageVariableOverrides")
    """Stage variables overridden for a canary release deployment, including new stage variables introduced in the
    canary. These stage variables are represented as a string-to-string map between stage variable names and their
    values."""

    use_stage_cache: Optional[bool] = Field(default=UNSET, alias="useStageCache")
    """A Boolean flag to indicate whether the canary deployment uses the stage cache or not."""


class CanarySettingsDict(TypedDict):
    percent_traffic: NotRequired[float]
    deployment_id: NotRequired[str]
    stage_variable_overrides: NotRequired[dict[str, str]]
    use_stage_cache: NotRequired[bool]
