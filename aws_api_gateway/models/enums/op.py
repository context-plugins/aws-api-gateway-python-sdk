from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Op(str, Enum):
    """An update operation to be performed with this PATCH request. The valid value can be add, remove, replace or copy.
    Not all valid operations are supported for a given resource. Support of the operations depends on specific
    operational contexts. Attempts to apply an unsupported operation on a resource will return an error message.."""

    ADD = "add"
    REMOVE = "remove"
    REPLACE = "replace"
    MOVE = "move"
    COPY = "copy"
    TEST = "test"

    __str__ = str.__str__


OpOrStr: TypeAlias = Annotated[Op | str, open_enum_validator(Op)]
