from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeploymentCanarySettings(SdkBaseModel):
    percent_traffic: Optional[float] = Field(default=UNSET, alias="percentTraffic")
    """The percentage (0.0-100.0) of traffic routed to the canary deployment."""

    stage_variable_overrides: Optional[dict[str, str]] = Field(default=UNSET, alias="stageVariableOverrides")
    """A stage variable overrides used for the canary release deployment. They can override existing stage variables or
    add new stage variables for the canary release deployment. These stage variables are represented as a
    string-to-string map between stage variable names and their values."""

    use_stage_cache: Optional[bool] = Field(default=UNSET, alias="useStageCache")
    """A Boolean flag to indicate whether the canary release deployment uses the stage cache or not."""


class DeploymentCanarySettingsDict(TypedDict):
    percent_traffic: NotRequired[float]
    stage_variable_overrides: NotRequired[dict[str, str]]
    use_stage_cache: NotRequired[bool]
