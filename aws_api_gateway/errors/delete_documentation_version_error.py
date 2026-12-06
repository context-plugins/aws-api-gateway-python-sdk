from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.conflict_exception import ConflictException
from ..models.not_found_exception import NotFoundException
from ..models.too_many_requests_exception import TooManyRequestsException
from ..models.unauthorized_exception import UnauthorizedException

DeleteDocumentationVersionErrorBody: TypeAlias = (
    BadRequestException
    | UnauthorizedException
    | NotFoundException
    | ConflictException
    | TooManyRequestsException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteDocumentationVersionError:
    def map(self, status_code: int, content: bytes) -> DeleteDocumentationVersionErrorBody:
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
                return decode_json[TooManyRequestsException](content)
            case _:
                return RawError(status_code, content)


delete_documentation_version_error_mapper: Final[
    ErrorMapper[DeleteDocumentationVersionErrorBody]
] = _DeleteDocumentationVersionError()
