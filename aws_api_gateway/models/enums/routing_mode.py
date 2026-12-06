from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoutingMode(str, Enum):
    """The routing mode."""

    API_MAPPING_ONLY = "API_MAPPING_ONLY"
    ROUTING_RULE_ONLY = "ROUTING_RULE_ONLY"
    ROUTING_RULE_THEN_API_MAPPING = "ROUTING_RULE_THEN_API_MAPPING"

    __str__ = str.__str__


RoutingModeOrStr: TypeAlias = Annotated[RoutingMode | str, open_enum_validator(RoutingMode)]
