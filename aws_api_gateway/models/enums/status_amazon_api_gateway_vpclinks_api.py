from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonApiGatewayVpclinksApi(str, Enum):
    """The status of the VPC link. The valid values are AVAILABLE, PENDING, DELETING, or FAILED. Deploying an API will
    wait if the status is PENDING and will fail if the status is DELETING."""

    AVAILABLE = "AVAILABLE"
    PENDING = "PENDING"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonApiGatewayVpclinksApiOrStr: TypeAlias = Annotated[
    StatusAmazonApiGatewayVpclinksApi | str, open_enum_validator(StatusAmazonApiGatewayVpclinksApi)
]
