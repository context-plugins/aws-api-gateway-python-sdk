from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorization import Authorization, AuthorizationDict
from .endpoint_configuration_request import EndpointConfigurationRequest, EndpointConfigurationRequestDict
from .portal_content import PortalContent, PortalContentDict


class V2PortalsRequestUpdatePortal(SdkBaseModel):
    authorization: Optional[Authorization] = Field(default=UNSET, alias="Authorization")
    endpoint_configuration: Optional[EndpointConfigurationRequest] = Field(default=UNSET, alias="EndpointConfiguration")
    included_portal_product_arns: Optional[list[str]] = Field(default=UNSET, alias="IncludedPortalProductArns")
    """The ARNs of the portal products included in the portal."""

    logo_uri: Optional[str] = Field(default=UNSET, alias="LogoUri")
    """The logo URI."""

    portal_content: Optional[PortalContent] = Field(default=UNSET, alias="PortalContent")
    rum_app_monitor_name: Optional[str] = Field(default=UNSET, alias="RumAppMonitorName")
    """The CloudWatch RUM app monitor name."""


class V2PortalsRequestUpdatePortalDict(TypedDict):
    authorization: NotRequired[AuthorizationDict]
    endpoint_configuration: NotRequired[EndpointConfigurationRequestDict]
    included_portal_product_arns: NotRequired[list[str]]
    logo_uri: NotRequired[str]
    portal_content: NotRequired[PortalContentDict]
    rum_app_monitor_name: NotRequired[str]
