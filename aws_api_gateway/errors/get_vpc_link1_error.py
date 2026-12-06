from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.apigateway_not_found_exception import ApigatewayNotFoundException
from ..models.apigateway_too_many_requests_exception import ApigatewayTooManyRequestsException

GetVpcLink1ErrorBody: TypeAlias = ApigatewayNotFoundException | ApigatewayTooManyRequestsException | RawError


@dataclass(frozen=True, slots=True)
class _GetVpcLink1Error:
    def map(self, status_code: int, content: bytes) -> GetVpcLink1ErrorBody:
        match status_code:
            case 404:
                return decode_json[ApigatewayNotFoundException](content)
            case 429:
                return decode_json[ApigatewayTooManyRequestsException](content)
            case _:
                return RawError(status_code, content)


get_vpc_link1_error_mapper: Final[ErrorMapper[GetVpcLink1ErrorBody]] = _GetVpcLink1Error()
