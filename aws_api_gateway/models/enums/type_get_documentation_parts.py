from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGetDocumentationParts(str, Enum):
    API = "API"
    AUTHORIZER = "AUTHORIZER"
    MODEL = "MODEL"
    RESOURCE = "RESOURCE"
    METHOD = "METHOD"
    PATH_PARAMETER = "PATH_PARAMETER"
    QUERY_PARAMETER = "QUERY_PARAMETER"
    REQUEST_HEADER = "REQUEST_HEADER"
    REQUEST_BODY = "REQUEST_BODY"
    RESPONSE = "RESPONSE"
    RESPONSE_HEADER = "RESPONSE_HEADER"
    RESPONSE_BODY = "RESPONSE_BODY"

    __str__ = str.__str__


TypeGetDocumentationPartsOrStr: TypeAlias = Annotated[
    TypeGetDocumentationParts | str, open_enum_validator(TypeGetDocumentationParts)
]
