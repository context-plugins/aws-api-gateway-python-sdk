from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainNameStatus(str, Enum):
    """The status of the domain name migration. The valid values are AVAILABLE, UPDATING, PENDING_CERTIFICATE_REIMPORT,
    and PENDING_OWNERSHIP_VERIFICATION. If the status is UPDATING, the domain cannot be modified further until the
    existing operation is complete. If it is AVAILABLE, the domain can be updated."""

    AVAILABLE = "AVAILABLE"
    UPDATING = "UPDATING"
    PENDING_CERTIFICATE_REIMPORT = "PENDING_CERTIFICATE_REIMPORT"
    PENDING_OWNERSHIP_VERIFICATION = "PENDING_OWNERSHIP_VERIFICATION"

    __str__ = str.__str__


DomainNameStatusOrStr: TypeAlias = Annotated[DomainNameStatus | str, open_enum_validator(DomainNameStatus)]
