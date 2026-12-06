from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.apigateway_bad_request_exception import ApigatewayBadRequestException
from ..models.apigateway_too_many_requests_exception import ApigatewayTooManyRequestsException

GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody: TypeAlias = (
    ApigatewayBadRequestException | ApigatewayTooManyRequestsException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetVpcLinksAmazonApiGatewayVpclinksApiError:
    def map(self, status_code: int, content: bytes) -> GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody:
        match status_code:
            case 400:
                return decode_json[ApigatewayBadRequestException](content)
            case 429:
                return decode_json[ApigatewayTooManyRequestsException](content)
            case _:
                return RawError(status_code, content)


get_vpc_links_amazon_api_gateway_vpclinks_api_error_mapper: Final[
    ErrorMapper[GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody]
] = _GetVpcLinksAmazonApiGatewayVpclinksApiError()
