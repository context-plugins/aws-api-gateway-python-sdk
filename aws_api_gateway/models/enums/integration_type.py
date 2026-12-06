from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntegrationType(str, Enum):
    """The integration type of an integration. One of the following: AWS: for integrating the route or method request
    with an AWS service action, including the Lambda function-invoking action. With the Lambda function-invoking action,
    this is referred to as the Lambda custom integration. With any other AWS service action, this is known as AWS
    integration. Supported only for WebSocket APIs. AWS_PROXY: for integrating the route or method request with a Lambda
    function or other AWS service action. This integration is also referred to as a Lambda proxy integration. HTTP: for
    integrating the route or meth"""

    AWS = "AWS"
    HTTP = "HTTP"
    MOCK = "MOCK"
    HTTP_PROXY = "HTTP_PROXY"
    AWS_PROXY = "AWS_PROXY"

    __str__ = str.__str__


IntegrationTypeOrStr: TypeAlias = Annotated[IntegrationType | str, open_enum_validator(IntegrationType)]
