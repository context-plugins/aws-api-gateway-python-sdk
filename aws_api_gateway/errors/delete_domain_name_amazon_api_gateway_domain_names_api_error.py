from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.apigateway_not_found_exception import ApigatewayNotFoundException
from ..models.apigateway_too_many_requests_exception import ApigatewayTooManyRequestsException

DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody: TypeAlias = (
    ApigatewayNotFoundException | ApigatewayTooManyRequestsException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteDomainNameAmazonApiGatewayDomainNamesApiError:
    def map(self, status_code: int, content: bytes) -> DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody:
        match status_code:
            case 404:
                return decode_json[ApigatewayNotFoundException](content)
            case 429:
                return decode_json[ApigatewayTooManyRequestsException](content)
            case _:
                return RawError(status_code, content)


delete_domain_name_amazon_api_gateway_domain_names_api_error_mapper: Final[
    ErrorMapper[DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody]
] = _DeleteDomainNameAmazonApiGatewayDomainNamesApiError()
