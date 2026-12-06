from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TryItStateV2PortalproductsProductrestendpointpagesRequest(str, Enum):
    """The try it state of the product REST endpoint page."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


TryItStateV2PortalproductsProductrestendpointpagesRequestOrStr: TypeAlias = Annotated[
    TryItStateV2PortalproductsProductrestendpointpagesRequest | str,
    open_enum_validator(TryItStateV2PortalproductsProductrestendpointpagesRequest),
]
