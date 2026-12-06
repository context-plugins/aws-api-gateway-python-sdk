from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorization import Authorization, AuthorizationDict
from .endpoint_configuration_response import EndpointConfigurationResponse, EndpointConfigurationResponseDict
from .enums.publish_status import PublishStatusOrStr
from .portal_content import PortalContent, PortalContentDict
from .status_exception import StatusException, StatusExceptionDict


class CreatePortalResponse(SdkBaseModel):
    authorization: Optional[Authorization] = Field(default=UNSET, alias="Authorization")
    endpoint_configuration: Optional[EndpointConfigurationResponse] = Field(
        default=UNSET, alias="EndpointConfiguration"
    )
    included_portal_product_arns: Optional[list[str]] = Field(default=UNSET, alias="IncludedPortalProductArns")
    """The ARNs of the portal products included in the portal."""

    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The timestamp when the portal configuration was last modified."""

    last_published: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastPublished")
    """The timestamp when the portal was last published."""

    last_published_description: Optional[str] = Field(default=UNSET, alias="LastPublishedDescription")
    """A user-written description of the changes made in the last published version of the portal."""

    portal_arn: Optional[str] = Field(default=UNSET, alias="PortalArn")
    """The ARN of the portal."""

    portal_content: Optional[PortalContent] = Field(default=UNSET, alias="PortalContent")
    portal_id: Optional[str] = Field(default=UNSET, alias="PortalId")
    """The portal identifier."""

    publish_status: Optional[PublishStatusOrStr] = Field(default=UNSET, alias="PublishStatus")
    """The current publishing status of the portal."""

    rum_app_monitor_name: Optional[str] = Field(default=UNSET, alias="RumAppMonitorName")
    """The name of the Amazon CloudWatch RUM app monitor."""

    status_exception: Optional[StatusException] = Field(default=UNSET, alias="StatusException")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags. Each tag element is associated with a given resource."""


class CreatePortalResponseDict(TypedDict):
    authorization: NotRequired[AuthorizationDict]
    endpoint_configuration: NotRequired[EndpointConfigurationResponseDict]
    included_portal_product_arns: NotRequired[list[str]]
    last_modified: NotRequired[RFC3339DateTime]
    last_published: NotRequired[RFC3339DateTime]
    last_published_description: NotRequired[str]
    portal_arn: NotRequired[str]
    portal_content: NotRequired[PortalContentDict]
    portal_id: NotRequired[str]
    publish_status: NotRequired[PublishStatusOrStr]
    rum_app_monitor_name: NotRequired[str]
    status_exception: NotRequired[StatusExceptionDict]
    tags: NotRequired[dict[str, str]]
