from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_certificate import ClientCertificate, ClientCertificateDict


class ClientCertificates(SdkBaseModel):
    items: Optional[list[ClientCertificate]] = UNSET
    """The current page of elements from this collection."""

    position: Optional[str] = UNSET
    """The current pagination position in the paged result set."""


class ClientCertificatesDict(TypedDict):
    items: NotRequired[list[ClientCertificateDict]]
    position: NotRequired[str]
