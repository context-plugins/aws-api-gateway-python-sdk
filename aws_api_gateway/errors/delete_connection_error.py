from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteConnectionErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _DeleteConnectionError:
    def map(self, status_code: int, content: bytes) -> DeleteConnectionErrorBody:
        match status_code:
            case 403 | 410 | 429:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


delete_connection_error_mapper: Final[ErrorMapper[DeleteConnectionErrorBody]] = _DeleteConnectionError()
