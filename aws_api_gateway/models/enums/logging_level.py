from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LoggingLevel(str, Enum):
    """Specifies the logging level for this route: INFO, ERROR, or OFF. This property affects the log entries pushed to
    Amazon CloudWatch Logs. Supported only for WebSocket APIs."""

    ERROR = "ERROR"
    INFO = "INFO"
    OFF = "OFF"

    __str__ = str.__str__


LoggingLevelOrStr: TypeAlias = Annotated[LoggingLevel | str, open_enum_validator(LoggingLevel)]
