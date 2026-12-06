from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorization import Authorization, AuthorizationDict
from .endpoint_configuration_response import EndpointConfigurationResponse, EndpointConfigurationResponseDict
from .enums.publish_status_update_portal_response import PublishStatusUpdatePortalResponseOrStr
from .portal_content import PortalContent, PortalContentDict
from .preview import Preview, PreviewDict
from .status_exception import StatusException, StatusExceptionDict


class UpdatePortalResponse(SdkBaseModel):
    authorization: Optional[Authorization] = Field(default=UNSET, alias="Authorization")
    endpoint_configuration: Optional[EndpointConfigurationResponse] = Field(
        default=UNSET, alias="EndpointConfiguration"
    )
    included_portal_product_arns: Optional[list[str]] = Field(default=UNSET, alias="IncludedPortalProductArns")
    """The ARNs of the portal products included in the portal."""

    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The timestamp when the portal was last modified."""

    last_published: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastPublished")
    """The timestamp when the portal was last published."""

    last_published_description: Optional[str] = Field(default=UNSET, alias="LastPublishedDescription")
    """The description associated with the last time the portal was published."""

    portal_arn: Optional[str] = Field(default=UNSET, alias="PortalArn")
    """The ARN of the portal."""

    portal_content: Optional[PortalContent] = Field(default=UNSET, alias="PortalContent")
    portal_id: Optional[str] = Field(default=UNSET, alias="PortalId")
    """The portal identifier."""

    preview: Optional[Preview] = Field(default=UNSET, alias="Preview")
    publish_status: Optional[PublishStatusUpdatePortalResponseOrStr] = Field(default=UNSET, alias="PublishStatus")
    """The publishStatus."""

    rum_app_monitor_name: Optional[str] = Field(default=UNSET, alias="RumAppMonitorName")
    """The CloudWatch RUM app monitor name."""

    status_exception: Optional[StatusException] = Field(default=UNSET, alias="StatusException")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags. Each tag element is associated with a given resource."""


class UpdatePortalResponseDict(TypedDict):
    authorization: NotRequired[AuthorizationDict]
    endpoint_configuration: NotRequired[EndpointConfigurationResponseDict]
    included_portal_product_arns: NotRequired[list[str]]
    last_modified: NotRequired[RFC3339DateTime]
    last_published: NotRequired[RFC3339DateTime]
    last_published_description: NotRequired[str]
    portal_arn: NotRequired[str]
    portal_content: NotRequired[PortalContentDict]
    portal_id: NotRequired[str]
    preview: NotRequired[PreviewDict]
    publish_status: NotRequired[PublishStatusUpdatePortalResponseOrStr]
    rum_app_monitor_name: NotRequired[str]
    status_exception: NotRequired[StatusExceptionDict]
    tags: NotRequired[dict[str, str]]
