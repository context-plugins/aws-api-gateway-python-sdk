from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .apigateway_access_log_settings import ApigatewayAccessLogSettings, ApigatewayAccessLogSettingsDict
from .route_settings import RouteSettings, RouteSettingsDict


class CreateStageResponse(SdkBaseModel):
    access_log_settings: Optional[ApigatewayAccessLogSettings] = Field(default=UNSET, alias="AccessLogSettings")
    api_gateway_managed: Optional[bool] = Field(default=UNSET, alias="ApiGatewayManaged")
    """Specifies whether a stage is managed by API Gateway. If you created an API using quick create, the $default stage
    is managed by API Gateway. You can't modify the $default stage."""

    auto_deploy: Optional[bool] = Field(default=UNSET, alias="AutoDeploy")
    """Specifies whether updates to an API automatically trigger a new deployment. The default value is false."""

    client_certificate_id: Optional[str] = Field(default=UNSET, alias="ClientCertificateId")
    """The identifier of a client certificate for a Stage. Supported only for WebSocket APIs."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The timestamp when the stage was created."""

    default_route_settings: Optional[RouteSettings] = Field(default=UNSET, alias="DefaultRouteSettings")
    deployment_id: Optional[str] = Field(default=UNSET, alias="DeploymentId")
    """The identifier of the Deployment that the Stage is associated with. Can't be updated if autoDeploy is enabled."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the stage."""

    last_deployment_status_message: Optional[str] = Field(default=UNSET, alias="LastDeploymentStatusMessage")
    """Describes the status of the last deployment of a stage. Supported only for stages with autoDeploy enabled."""

    last_updated_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDate")
    """The timestamp when the stage was last updated."""

    route_settings: Optional[dict[str, RouteSettings]] = Field(default=UNSET, alias="RouteSettings")
    """Route settings for the stage, by routeKey."""

    stage_name: Optional[str] = Field(default=UNSET, alias="StageName")
    """The name of the stage."""

    stage_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="StageVariables")
    """A map that defines the stage variables for a stage resource. Variable names can have alphanumeric and underscore
    characters, and the values must match [A-Za-z0-9-._~:/?#&amp;=,]+."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags. Each tag element is associated with a given resource."""


class CreateStageResponseDict(TypedDict):
    access_log_settings: NotRequired[ApigatewayAccessLogSettingsDict]
    api_gateway_managed: NotRequired[bool]
    auto_deploy: NotRequired[bool]
    client_certificate_id: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    default_route_settings: NotRequired[RouteSettingsDict]
    deployment_id: NotRequired[str]
    description: NotRequired[str]
    last_deployment_status_message: NotRequired[str]
    last_updated_date: NotRequired[RFC3339DateTime]
    route_settings: NotRequired[dict[str, RouteSettingsDict]]
    stage_name: NotRequired[str]
    stage_variables: NotRequired[dict[str, str]]
    tags: NotRequired[dict[str, str]]
