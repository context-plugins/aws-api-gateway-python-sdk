from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.apigateway_bad_request_exception import ApigatewayBadRequestException
from ..models.apigateway_not_found_exception import ApigatewayNotFoundException
from ..models.apigateway_too_many_requests_exception import ApigatewayTooManyRequestsException

DeletePortalProductSharingPolicyErrorBody: TypeAlias = (
    ApigatewayBadRequestException
    | AccessDeniedException
    | ApigatewayNotFoundException
    | ApigatewayTooManyRequestsException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeletePortalProductSharingPolicyError:
    def map(self, status_code: int, content: bytes) -> DeletePortalProductSharingPolicyErrorBody:
        match status_code:
            case 400:
                return decode_json[ApigatewayBadRequestException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ApigatewayNotFoundException](content)
            case 429:
                return decode_json[ApigatewayTooManyRequestsException](content)
            case _:
                return RawError(status_code, content)


delete_portal_product_sharing_policy_error_mapper: Final[
    ErrorMapper[DeletePortalProductSharingPolicyErrorBody]
] = _DeletePortalProductSharingPolicyError()
