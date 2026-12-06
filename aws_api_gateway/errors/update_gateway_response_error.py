from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.conflict_exception import ConflictException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.not_found_exception import NotFoundException
from ..models.unauthorized_exception import UnauthorizedException

UpdateGatewayResponseErrorBody: TypeAlias = (
    BadRequestException
    | UnauthorizedException
    | NotFoundException
    | ConflictException
    | LimitExceededException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateGatewayResponseError:
    def map(self, status_code: int, content: bytes) -> UpdateGatewayResponseErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[NotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[LimitExceededException](content)
            case _:
                return RawError(status_code, content)


update_gateway_response_error_mapper: Final[ErrorMapper[UpdateGatewayResponseErrorBody]] = _UpdateGatewayResponseError()
