from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecurityPolicy(str, Enum):
    """The Transport Layer Security (TLS) version of the security policy for this domain name. The valid values are
    TLS_1_0 and TLS_1_2."""

    TLS_1_0 = "TLS_1_0"
    TLS_1_2 = "TLS_1_2"

    __str__ = str.__str__


SecurityPolicyOrStr: TypeAlias = Annotated[SecurityPolicy | str, open_enum_validator(SecurityPolicy)]
