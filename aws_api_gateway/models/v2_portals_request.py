from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorization import Authorization, AuthorizationDict
from .endpoint_configuration_request import EndpointConfigurationRequest, EndpointConfigurationRequestDict
from .portal_content import PortalContent, PortalContentDict


class V2PortalsRequest(SdkBaseModel):
    authorization: Authorization = Field(alias="Authorization")
    endpoint_configuration: EndpointConfigurationRequest = Field(alias="EndpointConfiguration")
    included_portal_product_arns: Optional[list[str]] = Field(default=UNSET, alias="IncludedPortalProductArns")
    """The ARNs of the portal products included in the portal."""

    logo_uri: Optional[str] = Field(default=UNSET, alias="LogoUri")
    """The URI for the portal logo image that is displayed in the portal header."""

    portal_content: PortalContent = Field(alias="PortalContent")
    rum_app_monitor_name: Optional[str] = Field(default=UNSET, alias="RumAppMonitorName")
    """The name of the Amazon CloudWatch RUM app monitor for the portal."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags. Each tag element is associated with a given resource."""


class V2PortalsRequestDict(TypedDict):
    authorization: AuthorizationDict
    endpoint_configuration: EndpointConfigurationRequestDict
    included_portal_product_arns: NotRequired[list[str]]
    logo_uri: NotRequired[str]
    portal_content: PortalContentDict
    rum_app_monitor_name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
