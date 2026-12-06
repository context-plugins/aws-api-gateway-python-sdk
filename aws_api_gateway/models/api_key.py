from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ApiKey(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier of the API Key."""

    value: Optional[str] = UNSET
    """The value of the API Key."""

    name: Optional[str] = UNSET
    """The name of the API Key."""

    customer_id: Optional[str] = Field(default=UNSET, alias="customerId")
    """An Amazon Web Services Marketplace customer identifier, when integrating with the Amazon Web Services SaaS
    Marketplace."""

    description: Optional[str] = UNSET
    """The description of the API Key."""

    enabled: Optional[bool] = UNSET
    """Specifies whether the API Key can be used by callers."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdDate")
    """The timestamp when the API Key was created."""

    last_updated_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedDate")
    """The timestamp when the API Key was last updated."""

    stage_keys: Optional[list[str]] = Field(default=UNSET, alias="stageKeys")
    """A list of Stage resources that are associated with the ApiKey resource."""

    tags: Optional[dict[str, str]] = UNSET
    """The collection of tags. Each tag element is associated with a given resource."""


class ApiKeyDict(TypedDict):
    id: NotRequired[str]
    value: NotRequired[str]
    name: NotRequired[str]
    customer_id: NotRequired[str]
    description: NotRequired[str]
    enabled: NotRequired[bool]
    created_date: NotRequired[RFC3339DateTime]
    last_updated_date: NotRequired[RFC3339DateTime]
    stage_keys: NotRequired[list[str]]
    tags: NotRequired[dict[str, str]]
