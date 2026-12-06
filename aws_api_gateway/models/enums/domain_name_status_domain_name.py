from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainNameStatusDomainName(str, Enum):
    """The status of the DomainName migration. The valid values are AVAILABLE and UPDATING. If the status is UPDATING,
    the domain cannot be modified further until the existing operation is complete. If it is AVAILABLE, the domain can
    be updated."""

    AVAILABLE = "AVAILABLE"
    UPDATING = "UPDATING"
    PENDING = "PENDING"
    PENDING_CERTIFICATE_REIMPORT = "PENDING_CERTIFICATE_REIMPORT"
    PENDING_OWNERSHIP_VERIFICATION = "PENDING_OWNERSHIP_VERIFICATION"
    FAILED = "FAILED"

    __str__ = str.__str__


DomainNameStatusDomainNameOrStr: TypeAlias = Annotated[
    DomainNameStatusDomainName | str, open_enum_validator(DomainNameStatusDomainName)
]
