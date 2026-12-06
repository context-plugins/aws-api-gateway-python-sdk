from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.not_found_exception import NotFoundException
from ..models.too_many_requests_exception import TooManyRequestsException
from ..models.unauthorized_exception import UnauthorizedException

GetClientCertificatesErrorBody: TypeAlias = (
    BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetClientCertificatesError:
    def map(self, status_code: int, content: bytes) -> GetClientCertificatesErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[NotFoundException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case _:
                return RawError(status_code, content)


get_client_certificates_error_mapper: Final[ErrorMapper[GetClientCertificatesErrorBody]] = _GetClientCertificatesError()
