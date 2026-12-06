from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizerType(str, Enum):
    """The authorizer type. Specify REQUEST for a Lambda function using incoming request parameters. Specify JWT to use
    JSON Web Tokens (supported only for HTTP APIs)."""

    REQUEST = "REQUEST"
    JWT = "JWT"

    __str__ = str.__str__


AuthorizerTypeOrStr: TypeAlias = Annotated[AuthorizerType | str, open_enum_validator(AuthorizerType)]
