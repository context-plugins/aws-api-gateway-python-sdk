from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .canary_settings import CanarySettings, CanarySettingsDict
from .enums.cache_cluster_size import CacheClusterSizeOrStr


class RestapisStagesRequest(SdkBaseModel):
    stage_name: str = Field(alias="stageName")
    """The name for the Stage resource. Stage names can only contain alphanumeric characters, hyphens, and underscores.
    Maximum length is 128 characters."""

    deployment_id: str = Field(alias="deploymentId")
    """The identifier of the Deployment resource for the Stage resource."""

    description: Optional[str] = UNSET
    """The description of the Stage resource."""

    cache_cluster_enabled: Optional[bool] = Field(default=UNSET, alias="cacheClusterEnabled")
    """Whether cache clustering is enabled for the stage."""

    cache_cluster_size: Optional[CacheClusterSizeOrStr] = Field(default=UNSET, alias="cacheClusterSize")
    """The stage's cache capacity in GB. For more information about choosing a cache size, see Enabling API caching to
    enhance responsiveness."""

    variables: Optional[dict[str, str]] = UNSET
    """A map that defines the stage variables for the new Stage resource. Variable names can have alphanumeric and
    underscore characters, and the values must match [A-Za-z0-9-._~:/?#&=,]+."""

    documentation_version: Optional[str] = Field(default=UNSET, alias="documentationVersion")
    """The version of the associated API documentation."""

    canary_settings: Optional[CanarySettings] = Field(default=UNSET, alias="canarySettings")
    tracing_enabled: Optional[bool] = Field(default=UNSET, alias="tracingEnabled")
    """Specifies whether active tracing with X-ray is enabled for the Stage."""

    tags: Optional[dict[str, str]] = UNSET
    """The key-value map of strings. The valid character set is [a-zA-Z+-=._:/]. The tag key can be up to 128 characters
    and must not start with aws:. The tag value can be up to 256 characters."""


class RestapisStagesRequestDict(TypedDict):
    stage_name: str
    deployment_id: str
    description: NotRequired[str]
    cache_cluster_enabled: NotRequired[bool]
    cache_cluster_size: NotRequired[CacheClusterSizeOrStr]
    variables: NotRequired[dict[str, str]]
    documentation_version: NotRequired[str]
    canary_settings: NotRequired[CanarySettingsDict]
    tracing_enabled: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
