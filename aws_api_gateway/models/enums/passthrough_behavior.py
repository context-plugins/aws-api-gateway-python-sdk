from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PassthroughBehavior(str, Enum):
    """Specifies the pass-through behavior for incoming requests based on the Content-Type header in the request, and
    the available mapping templates specified as the requestTemplates property on the Integration resource. There are
    three valid values: WHEN_NO_MATCH, WHEN_NO_TEMPLATES, and NEVER. Supported only for WebSocket APIs. WHEN_NO_MATCH
    passes the request body for unmapped content types through to the integration backend without transformation. NEVER
    rejects unmapped content types with an HTTP 415 Unsupported Media Type response. WHEN_NO_TEMPLATES allows
    pass-through when the integration has n"""

    WHEN_NO_MATCH = "WHEN_NO_MATCH"
    NEVER = "NEVER"
    WHEN_NO_TEMPLATES = "WHEN_NO_TEMPLATES"

    __str__ = str.__str__


PassthroughBehaviorOrStr: TypeAlias = Annotated[PassthroughBehavior | str, open_enum_validator(PassthroughBehavior)]
