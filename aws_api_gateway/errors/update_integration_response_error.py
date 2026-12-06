from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.apigateway_bad_request_exception import ApigatewayBadRequestException
from ..models.apigateway_conflict_exception import ApigatewayConflictException
from ..models.apigateway_not_found_exception import ApigatewayNotFoundException
from ..models.apigateway_too_many_requests_exception import ApigatewayTooManyRequestsException

UpdateIntegrationResponseErrorBody: TypeAlias = (
    ApigatewayBadRequestException
    | ApigatewayNotFoundException
    | ApigatewayConflictException
    | ApigatewayTooManyRequestsException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateIntegrationResponseError:
    def map(self, status_code: int, content: bytes) -> UpdateIntegrationResponseErrorBody:
        match status_code:
            case 400:
                return decode_json[ApigatewayBadRequestException](content)
            case 404:
                return decode_json[ApigatewayNotFoundException](content)
            case 409:
                return decode_json[ApigatewayConflictException](content)
            case 429:
                return decode_json[ApigatewayTooManyRequestsException](content)
            case _:
                return RawError(status_code, content)


update_integration_response_error_mapper: Final[
    ErrorMapper[UpdateIntegrationResponseErrorBody]
] = _UpdateIntegrationResponseError()
