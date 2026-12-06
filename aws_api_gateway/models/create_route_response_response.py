from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter_constraints import ParameterConstraints, ParameterConstraintsDict


class CreateRouteResponseResponse(SdkBaseModel):
    model_selection_expression: Optional[str] = Field(default=UNSET, alias="ModelSelectionExpression")
    """Represents the model selection expression of a route response. Supported only for WebSocket APIs."""

    response_models: Optional[dict[str, str]] = Field(default=UNSET, alias="ResponseModels")
    """Represents the response models of a route response."""

    response_parameters: Optional[dict[str, ParameterConstraints]] = Field(default=UNSET, alias="ResponseParameters")
    """Represents the response parameters of a route response."""

    route_response_id: Optional[str] = Field(default=UNSET, alias="RouteResponseId")
    """Represents the identifier of a route response."""

    route_response_key: Optional[str] = Field(default=UNSET, alias="RouteResponseKey")
    """Represents the route response key of a route response."""


class CreateRouteResponseResponseDict(TypedDict):
    model_selection_expression: NotRequired[str]
    response_models: NotRequired[dict[str, str]]
    response_parameters: NotRequired[dict[str, ParameterConstraintsDict]]
    route_response_id: NotRequired[str]
    route_response_key: NotRequired[str]
