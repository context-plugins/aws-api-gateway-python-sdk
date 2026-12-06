from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stage_key import StageKey, StageKeyDict


class ApikeysRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the ApiKey."""

    description: Optional[str] = UNSET
    """The description of the ApiKey."""

    enabled: Optional[bool] = UNSET
    """Specifies whether the ApiKey can be used by callers."""

    generate_distinct_id: Optional[bool] = Field(default=UNSET, alias="generateDistinctId")
    """Specifies whether (true) or not (false) the key identifier is distinct from the created API key value. This
    parameter is deprecated and should not be used."""

    value: Optional[str] = UNSET
    """Specifies a value of the API key."""

    stage_keys: Optional[list[StageKey]] = Field(default=UNSET, alias="stageKeys")
    """DEPRECATED FOR USAGE PLANS - Specifies stages associated with the API key."""

    customer_id: Optional[str] = Field(default=UNSET, alias="customerId")
    """An Amazon Web Services Marketplace customer identifier, when integrating with the Amazon Web Services SaaS
    Marketplace."""

    tags: Optional[dict[str, str]] = UNSET
    """The key-value map of strings. The valid character set is [a-zA-Z+-=._:/]. The tag key can be up to 128 characters
    and must not start with aws:. The tag value can be up to 256 characters."""


class ApikeysRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    enabled: NotRequired[bool]
    generate_distinct_id: NotRequired[bool]
    value: NotRequired[str]
    stage_keys: NotRequired[list[StageKeyDict]]
    customer_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
