from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.apigateway_not_found_exception import ApigatewayNotFoundException
from ..models.apigateway_too_many_requests_exception import ApigatewayTooManyRequestsException

GetModelTemplateAmazonApiGatewayOperationsApiErrorBody: TypeAlias = (
    ApigatewayNotFoundException | ApigatewayTooManyRequestsException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetModelTemplateAmazonApiGatewayOperationsApiError:
    def map(self, status_code: int, content: bytes) -> GetModelTemplateAmazonApiGatewayOperationsApiErrorBody:
        match status_code:
            case 404:
                return decode_json[ApigatewayNotFoundException](content)
            case 429:
                return decode_json[ApigatewayTooManyRequestsException](content)
            case _:
                return RawError(status_code, content)


get_model_template_amazon_api_gateway_operations_api_error_mapper: Final[
    ErrorMapper[GetModelTemplateAmazonApiGatewayOperationsApiErrorBody]
] = _GetModelTemplateAmazonApiGatewayOperationsApiError()
