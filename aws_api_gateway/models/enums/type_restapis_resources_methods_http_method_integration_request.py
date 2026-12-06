from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRestapisResourcesMethodsHttpMethodIntegrationRequest(str, Enum):
    """Specifies a put integration input's type."""

    HTTP = "HTTP"
    AWS = "AWS"
    MOCK = "MOCK"
    HTTP_PROXY = "HTTP_PROXY"
    AWS_PROXY = "AWS_PROXY"

    __str__ = str.__str__


TypeRestapisResourcesMethodsHttpMethodIntegrationRequestOrStr: TypeAlias = Annotated[
    TypeRestapisResourcesMethodsHttpMethodIntegrationRequest | str,
    open_enum_validator(TypeRestapisResourcesMethodsHttpMethodIntegrationRequest),
]
