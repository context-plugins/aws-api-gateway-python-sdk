from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .acm_managed import AcmManaged, AcmManagedDict


class EndpointConfigurationRequest(SdkBaseModel):
    acm_managed: Optional[AcmManaged] = Field(default=UNSET, alias="AcmManaged")
    none: Optional[dict[str, Any]] = Field(default=UNSET, alias="None")


class EndpointConfigurationRequestDict(TypedDict):
    acm_managed: NotRequired[AcmManagedDict]
    none: NotRequired[dict[str, Any]]
