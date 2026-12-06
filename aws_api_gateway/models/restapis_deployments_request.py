from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_canary_settings import DeploymentCanarySettings, DeploymentCanarySettingsDict
from .enums.cache_cluster_size import CacheClusterSizeOrStr


class RestapisDeploymentsRequest(SdkBaseModel):
    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The name of the Stage resource for the Deployment resource to create."""

    stage_description: Optional[str] = Field(default=UNSET, alias="stageDescription")
    """The description of the Stage resource for the Deployment resource to create."""

    description: Optional[str] = UNSET
    """The description for the Deployment resource to create."""

    cache_cluster_enabled: Optional[bool] = Field(default=UNSET, alias="cacheClusterEnabled")
    """Enables a cache cluster for the Stage resource specified in the input."""

    cache_cluster_size: Optional[CacheClusterSizeOrStr] = Field(default=UNSET, alias="cacheClusterSize")
    """The stage's cache capacity in GB. For more information about choosing a cache size, see Enabling API caching to
    enhance responsiveness."""

    variables: Optional[dict[str, str]] = UNSET
    """A map that defines the stage variables for the Stage resource that is associated with the new deployment.
    Variable names can have alphanumeric and underscore characters, and the values must match
    [A-Za-z0-9-._~:/?#&=,]+."""

    canary_settings: Optional[DeploymentCanarySettings] = Field(default=UNSET, alias="canarySettings")
    tracing_enabled: Optional[bool] = Field(default=UNSET, alias="tracingEnabled")
    """Specifies whether active tracing with X-ray is enabled for the Stage."""


class RestapisDeploymentsRequestDict(TypedDict):
    stage_name: NotRequired[str]
    stage_description: NotRequired[str]
    description: NotRequired[str]
    cache_cluster_enabled: NotRequired[bool]
    cache_cluster_size: NotRequired[CacheClusterSizeOrStr]
    variables: NotRequired[dict[str, str]]
    canary_settings: NotRequired[DeploymentCanarySettingsDict]
    tracing_enabled: NotRequired[bool]
