from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoutingModeBasepathmappingonly(str, Enum):
    """The routing mode for this domain name. The routing mode determines how API Gateway sends traffic from your custom
    domain name to your private APIs."""

    BASE_PATH_MAPPING_ONLY = "BASE_PATH_MAPPING_ONLY"
    ROUTING_RULE_ONLY = "ROUTING_RULE_ONLY"
    ROUTING_RULE_THEN_BASE_PATH_MAPPING = "ROUTING_RULE_THEN_BASE_PATH_MAPPING"

    __str__ = str.__str__


RoutingModeBasepathmappingonlyOrStr: TypeAlias = Annotated[
    RoutingModeBasepathmappingonly | str, open_enum_validator(RoutingModeBasepathmappingonly)
]
