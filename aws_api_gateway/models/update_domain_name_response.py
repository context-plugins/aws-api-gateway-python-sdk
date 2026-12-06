from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .apigateway_mutual_tls_authentication import (
    ApigatewayMutualTlsAuthentication,
    ApigatewayMutualTlsAuthenticationDict,
)
from .domain_name_configuration import DomainNameConfiguration, DomainNameConfigurationDict
from .enums.routing_mode import RoutingModeOrStr


class UpdateDomainNameResponse(SdkBaseModel):
    api_mapping_selection_expression: Optional[str] = Field(default=UNSET, alias="ApiMappingSelectionExpression")
    """The API mapping selection expression."""

    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The name of the DomainName resource."""

    domain_name_arn: Optional[str] = Field(default=UNSET, alias="DomainNameArn")
    """The ARN of the DomainName resource."""

    domain_name_configurations: Optional[list[DomainNameConfiguration]] = Field(
        default=UNSET, alias="DomainNameConfigurations"
    )
    """The domain name configurations."""

    mutual_tls_authentication: Optional[ApigatewayMutualTlsAuthentication] = Field(
        default=UNSET, alias="MutualTlsAuthentication"
    )
    routing_mode: Optional[RoutingModeOrStr] = Field(default=UNSET, alias="RoutingMode")
    """The routing mode."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The collection of tags associated with a domain name."""


class UpdateDomainNameResponseDict(TypedDict):
    api_mapping_selection_expression: NotRequired[str]
    domain_name: NotRequired[str]
    domain_name_arn: NotRequired[str]
    domain_name_configurations: NotRequired[list[DomainNameConfigurationDict]]
    mutual_tls_authentication: NotRequired[ApigatewayMutualTlsAuthenticationDict]
    routing_mode: NotRequired[RoutingModeOrStr]
    tags: NotRequired[dict[str, str]]
