from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.payload_too_large_exception import PayloadTooLargeException

PostToConnectionErrorBody: TypeAlias = dict[str, Any] | PayloadTooLargeException | RawError


@dataclass(frozen=True, slots=True)
class _PostToConnectionError:
    def map(self, status_code: int, content: bytes) -> PostToConnectionErrorBody:
        match status_code:
            case 403 | 410 | 429:
                return decode_json[dict[str, Any]](content)
            case 413:
                return decode_json[PayloadTooLargeException](content)
            case _:
                return RawError(status_code, content)


post_to_connection_error_mapper: Final[ErrorMapper[PostToConnectionErrorBody]] = _PostToConnectionError()
