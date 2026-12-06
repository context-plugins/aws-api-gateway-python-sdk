from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonApiGatewayDocumentationApi(str, Enum):
    """The type of API entity to which the documentation content applies. Valid values are API, AUTHORIZER, MODEL,
    RESOURCE, METHOD, PATH_PARAMETER, QUERY_PARAMETER, REQUEST_HEADER, REQUEST_BODY, RESPONSE, RESPONSE_HEADER, and
    RESPONSE_BODY. Content inheritance does not apply to any entity of the API, AUTHORIZER, METHOD, MODEL, REQUEST_BODY,
    or RESOURCE type."""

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


TypeAmazonApiGatewayDocumentationApiOrStr: TypeAlias = Annotated[
    TypeAmazonApiGatewayDocumentationApi | str, open_enum_validator(TypeAmazonApiGatewayDocumentationApi)
]
