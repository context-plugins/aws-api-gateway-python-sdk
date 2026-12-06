from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_rule_match_base_paths import RoutingRuleMatchBasePaths, RoutingRuleMatchBasePathsDict
from .routing_rule_match_headers import RoutingRuleMatchHeaders, RoutingRuleMatchHeadersDict


class RoutingRuleCondition(SdkBaseModel):
    match_base_paths: Optional[RoutingRuleMatchBasePaths] = Field(default=UNSET, alias="MatchBasePaths")
    match_headers: Optional[RoutingRuleMatchHeaders] = Field(default=UNSET, alias="MatchHeaders")


class RoutingRuleConditionDict(TypedDict):
    match_base_paths: NotRequired[RoutingRuleMatchBasePathsDict]
    match_headers: NotRequired[RoutingRuleMatchHeadersDict]
