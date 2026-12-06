from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizationType(str, Enum):
    """The authorization type for the route. For WebSocket APIs, valid values are NONE for open access, AWS_IAM for
    using AWS IAM permissions, and CUSTOM for using a Lambda authorizer For HTTP APIs, valid values are NONE for open
    access, JWT for using JSON Web Tokens, AWS_IAM for using AWS IAM permissions, and CUSTOM for using a Lambda
    authorizer."""

    NONE = "NONE"
    AWS_IAM = "AWS_IAM"
    CUSTOM = "CUSTOM"
    JWT = "JWT"

    __str__ = str.__str__


AuthorizationTypeOrStr: TypeAlias = Annotated[AuthorizationType | str, open_enum_validator(AuthorizationType)]
