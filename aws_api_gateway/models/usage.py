from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Usage(SdkBaseModel):
    usage_plan_id: Optional[str] = Field(default=UNSET, alias="usagePlanId")
    """The plan Id associated with this usage data."""

    start_date: Optional[str] = Field(default=UNSET, alias="startDate")
    """The starting date of the usage data."""

    end_date: Optional[str] = Field(default=UNSET, alias="endDate")
    """The ending date of the usage data."""

    items: Optional[dict[str, Any]] = UNSET
    """The usage data, as daily logs of used and remaining quotas, over the specified time interval indexed over the API
    keys in a usage plan. For example, {..., "values" : { "{api_key}" : [ [0, 100], [10, 90], [100, 10]]}, where
    {api_key} stands for an API key value and the daily log entry is of the format [used quota, remaining quota]."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class UsageDict(TypedDict):
    usage_plan_id: NotRequired[str]
    start_date: NotRequired[str]
    end_date: NotRequired[str]
    items: NotRequired[dict[str, Any]]
    position: NotRequired[str]
