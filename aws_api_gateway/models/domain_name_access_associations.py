from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_name_access_association import DomainNameAccessAssociation, DomainNameAccessAssociationDict


class DomainNameAccessAssociations(SdkBaseModel):
    items: Optional[list[DomainNameAccessAssociation]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class DomainNameAccessAssociationsDict(TypedDict):
    items: NotRequired[list[DomainNameAccessAssociationDict]]
    position: NotRequired[str]
