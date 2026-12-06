from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorization import Authorization, AuthorizationDict
from .endpoint_configuration_response import EndpointConfigurationResponse, EndpointConfigurationResponseDict
from .enums.publish_status_portal_summary import PublishStatusPortalSummaryOrStr
from .portal_content import PortalContent, PortalContentDict
from .preview import Preview, PreviewDict
from .status_exception import StatusException, StatusExceptionDict


class PortalSummary(SdkBaseModel):
    authorization: Authorization = Field(alias="Authorization")
    endpoint_configuration: EndpointConfigurationResponse = Field(alias="EndpointConfiguration")
    included_portal_product_arns: list[str] = Field(alias="IncludedPortalProductArns")
    """The ARNs of the portal products included in the portal."""

    last_modified: RFC3339DateTime = Field(alias="LastModified")
    """The timestamp when the portal was last modified."""

    last_published: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastPublished")
    """The timestamp when the portal was last published."""

    last_published_description: Optional[str] = Field(default=UNSET, alias="LastPublishedDescription")
    """The description of the portal the last time it was published."""

    portal_arn: str = Field(alias="PortalArn")
    """The ARN of the portal."""

    portal_content: PortalContent = Field(alias="PortalContent")
    portal_id: str = Field(alias="PortalId")
    """The portal identifier."""

    preview: Optional[Preview] = Field(default=UNSET, alias="Preview")
    publish_status: Optional[PublishStatusPortalSummaryOrStr] = Field(default=UNSET, alias="PublishStatus")
    """The publish status."""

    rum_app_monitor_name: Optional[str] = Field(default=UNSET, alias="RumAppMonitorName")
    """The CloudWatch RUM app monitor name."""

    status_exception: Optional[StatusException] = Field(default=UNSET, alias="StatusException")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags. Each tag element is associated with a given resource."""


class PortalSummaryDict(TypedDict):
    authorization: AuthorizationDict
    endpoint_configuration: EndpointConfigurationResponseDict
    included_portal_product_arns: list[str]
    last_modified: RFC3339DateTime
    last_published: NotRequired[RFC3339DateTime]
    last_published_description: NotRequired[str]
    portal_arn: str
    portal_content: PortalContentDict
    portal_id: str
    preview: NotRequired[PreviewDict]
    publish_status: NotRequired[PublishStatusPortalSummaryOrStr]
    rum_app_monitor_name: NotRequired[str]
    status_exception: NotRequired[StatusExceptionDict]
    tags: NotRequired[dict[str, str]]
