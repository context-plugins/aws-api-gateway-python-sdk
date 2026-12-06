from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonApiGatewayDomainNamesApi(str, Enum):
    REGIONAL = "REGIONAL"
    EDGE = "EDGE"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


TypeAmazonApiGatewayDomainNamesApiOrStr: TypeAlias = Annotated[
    TypeAmazonApiGatewayDomainNamesApi | str, open_enum_validator(TypeAmazonApiGatewayDomainNamesApi)
]
