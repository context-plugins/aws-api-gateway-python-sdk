from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The authorizer type. Valid values are TOKEN for a Lambda function using a single authorization token submitted in
    a custom header, REQUEST for a Lambda function using incoming request parameters, and COGNITO_USER_POOLS for using
    an Amazon Cognito user pool."""

    TOKEN = "TOKEN"
    REQUEST = "REQUEST"
    COGNITO_USER_POOLS = "COGNITO_USER_POOLS"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
