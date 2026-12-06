from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .apigateway_access_log_settings import ApigatewayAccessLogSettings, ApigatewayAccessLogSettingsDict
from .route_settings import RouteSettings, RouteSettingsDict


class V2ApisStagesRequest(SdkBaseModel):
    access_log_settings: Optional[ApigatewayAccessLogSettings] = Field(default=UNSET, alias="AccessLogSettings")
    auto_deploy: Optional[bool] = Field(default=UNSET, alias="AutoDeploy")
    """Specifies whether updates to an API automatically trigger a new deployment. The default value is false."""

    client_certificate_id: Optional[str] = Field(default=UNSET, alias="ClientCertificateId")
    """The identifier of a client certificate for a Stage. Supported only for WebSocket APIs."""

    default_route_settings: Optional[RouteSettings] = Field(default=UNSET, alias="DefaultRouteSettings")
    deployment_id: Optional[str] = Field(default=UNSET, alias="DeploymentId")
    """The deployment identifier of the API stage."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the API stage."""

    route_settings: Optional[dict[str, RouteSettings]] = Field(default=UNSET, alias="RouteSettings")
    """Route settings for the stage, by routeKey."""

    stage_name: str = Field(alias="StageName")
    """The name of the stage."""

    stage_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="StageVariables")
    """A map that defines the stage variables for a Stage. Variable names can have alphanumeric and underscore
    characters, and the values must match [A-Za-z0-9-._~:/?#&amp;=,]+."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags. Each tag element is associated with a given resource."""


class V2ApisStagesRequestDict(TypedDict):
    access_log_settings: NotRequired[ApigatewayAccessLogSettingsDict]
    auto_deploy: NotRequired[bool]
    client_certificate_id: NotRequired[str]
    default_route_settings: NotRequired[RouteSettingsDict]
    deployment_id: NotRequired[str]
    description: NotRequired[str]
    route_settings: NotRequired[dict[str, RouteSettingsDict]]
    stage_name: str
    stage_variables: NotRequired[dict[str, str]]
    tags: NotRequired[dict[str, str]]
