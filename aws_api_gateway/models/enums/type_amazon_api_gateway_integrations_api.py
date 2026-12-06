from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonApiGatewayIntegrationsApi(str, Enum):
    """Specifies an API method integration type. The valid value is one of the following: For the HTTP and HTTP proxy
    integrations, each integration can specify a protocol (http/https), port and path. Standard 80 and 443 ports are
    supported as well as custom ports above 1024. An HTTP or HTTP proxy integration with a connectionType of VPC_LINK is
    referred to as a private integration and uses a VpcLink to connect API Gateway to a network load balancer of a
    VPC."""

    HTTP = "HTTP"
    AWS = "AWS"
    MOCK = "MOCK"
    HTTP_PROXY = "HTTP_PROXY"
    AWS_PROXY = "AWS_PROXY"

    __str__ = str.__str__


TypeAmazonApiGatewayIntegrationsApiOrStr: TypeAlias = Annotated[
    TypeAmazonApiGatewayIntegrationsApi | str, open_enum_validator(TypeAmazonApiGatewayIntegrationsApi)
]
