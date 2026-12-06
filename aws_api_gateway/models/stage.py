from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .access_log_settings import AccessLogSettings, AccessLogSettingsDict
from .canary_settings import CanarySettings, CanarySettingsDict
from .enums.cache_cluster_size import CacheClusterSizeOrStr
from .enums.cache_cluster_status import CacheClusterStatusOrStr
from .method_setting import MethodSetting, MethodSettingDict


class Stage(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The identifier of the Deployment that the stage points to."""

    client_certificate_id: Optional[str] = Field(default=UNSET, alias="clientCertificateId")
    """The identifier of a client certificate for an API stage."""

    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The name of the stage is the first path segment in the Uniform Resource Identifier (URI) of a call to API
    Gateway. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128
    characters."""

    description: Optional[str] = UNSET
    """The stage's description."""

    cache_cluster_enabled: Optional[bool] = Field(default=UNSET, alias="cacheClusterEnabled")
    """Specifies whether a cache cluster is enabled for the stage. To activate a method-level cache, set CachingEnabled
    to true for a method."""

    cache_cluster_size: Optional[CacheClusterSizeOrStr] = Field(default=UNSET, alias="cacheClusterSize")
    """The stage's cache capacity in GB. For more information about choosing a cache size, see Enabling API caching to
    enhance responsiveness."""

    cache_cluster_status: Optional[CacheClusterStatusOrStr] = Field(default=UNSET, alias="cacheClusterStatus")
    """The status of the cache cluster for the stage, if enabled."""

    method_settings: Optional[dict[str, MethodSetting]] = Field(default=UNSET, alias="methodSettings")
    r"""A map that defines the method settings for a Stage resource. Keys (designated as /{method_setting_key below) are
    method paths defined as {resource_path}/{http_method} for an individual method override, or /\*/\* for overriding
    all methods in the stage."""

    variables: Optional[dict[str, str]] = UNSET
    """A map that defines the stage variables for a Stage resource. Variable names can have alphanumeric and underscore
    characters, and the values must match [A-Za-z0-9-._~:/?#&=,]+."""

    documentation_version: Optional[str] = Field(default=UNSET, alias="documentationVersion")
    """The version of the associated API documentation."""

    access_log_settings: Optional[AccessLogSettings] = Field(default=UNSET, alias="accessLogSettings")
    canary_settings: Optional[CanarySettings] = Field(default=UNSET, alias="canarySettings")
    tracing_enabled: Optional[bool] = Field(default=UNSET, alias="tracingEnabled")
    """Specifies whether active tracing with X-ray is enabled for the Stage."""

    web_acl_arn: Optional[str] = Field(default=UNSET, alias="webAclArn")
    """The ARN of the WebAcl associated with the Stage."""

    tags: Optional[dict[str, str]] = UNSET
    """The collection of tags. Each tag element is associated with a given resource."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdDate")
    """The timestamp when the stage was created."""

    last_updated_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedDate")
    """The timestamp when the stage last updated."""


class StageDict(TypedDict):
    deployment_id: NotRequired[str]
    client_certificate_id: NotRequired[str]
    stage_name: NotRequired[str]
    description: NotRequired[str]
    cache_cluster_enabled: NotRequired[bool]
    cache_cluster_size: NotRequired[CacheClusterSizeOrStr]
    cache_cluster_status: NotRequired[CacheClusterStatusOrStr]
    method_settings: NotRequired[dict[str, MethodSettingDict]]
    variables: NotRequired[dict[str, str]]
    documentation_version: NotRequired[str]
    access_log_settings: NotRequired[AccessLogSettingsDict]
    canary_settings: NotRequired[CanarySettingsDict]
    tracing_enabled: NotRequired[bool]
    web_acl_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    created_date: NotRequired[RFC3339DateTime]
    last_updated_date: NotRequired[RFC3339DateTime]
