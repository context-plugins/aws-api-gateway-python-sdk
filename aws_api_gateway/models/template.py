from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Template(SdkBaseModel):
    value: Optional[str] = UNSET
    """The Apache Velocity Template Language (VTL) template content used for the template resource."""


class TemplateDict(TypedDict):
    value: NotRequired[str]
