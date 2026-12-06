from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter_constraints import ParameterConstraints, ParameterConstraintsDict


class V2ApisRoutesRouteresponsesRouteResponseIdRequest(SdkBaseModel):
    model_selection_expression: Optional[str] = Field(default=UNSET, alias="ModelSelectionExpression")
    """The model selection expression for the route response. Supported only for WebSocket APIs."""

    response_models: Optional[dict[str, str]] = Field(default=UNSET, alias="ResponseModels")
    """The response models for the route response."""

    response_parameters: Optional[dict[str, ParameterConstraints]] = Field(default=UNSET, alias="ResponseParameters")
    """The route response parameters."""

    route_response_key: Optional[str] = Field(default=UNSET, alias="RouteResponseKey")
    """The route response key."""


class V2ApisRoutesRouteresponsesRouteResponseIdRequestDict(TypedDict):
    model_selection_expression: NotRequired[str]
    response_models: NotRequired[dict[str, str]]
    response_parameters: NotRequired[dict[str, ParameterConstraintsDict]]
    route_response_key: NotRequired[str]
