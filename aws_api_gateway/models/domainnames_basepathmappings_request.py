from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainnamesBasepathmappingsRequest(SdkBaseModel):
    base_path: Optional[str] = Field(default=UNSET, alias="basePath")
    """The base path name that callers of the API must provide as part of the URL after the domain name. This value must
    be unique for all of the mappings across a single API. Specify '(none)' if you do not want callers to specify a base
    path name after the domain name."""

    rest_api_id: str = Field(alias="restApiId")
    """The string identifier of the associated RestApi."""

    stage: Optional[str] = UNSET
    """The name of the API's stage that you want to use for this mapping. Specify '(none)' if you want callers to
    explicitly specify the stage name after any base path name."""


class DomainnamesBasepathmappingsRequestDict(TypedDict):
    base_path: NotRequired[str]
    rest_api_id: str
    stage: NotRequired[str]
