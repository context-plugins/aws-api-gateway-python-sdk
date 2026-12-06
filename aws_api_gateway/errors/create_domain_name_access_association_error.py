from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.conflict_exception import ConflictException
from ..models.limit_exceeded_exception import LimitExceededException
from ..models.unauthorized_exception import UnauthorizedException

CreateDomainNameAccessAssociationErrorBody: TypeAlias = (
    BadRequestException | UnauthorizedException | ConflictException | LimitExceededException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateDomainNameAccessAssociationError:
    def map(self, status_code: int, content: bytes) -> CreateDomainNameAccessAssociationErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[LimitExceededException](content)
            case _:
                return RawError(status_code, content)


create_domain_name_access_association_error_mapper: Final[
    ErrorMapper[CreateDomainNameAccessAssociationErrorBody]
] = _CreateDomainNameAccessAssociationError()
