from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientcertificatesRequestGenerateClientCertificate(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the ClientCertificate."""

    tags: Optional[dict[str, str]] = UNSET
    """The key-value map of strings. The valid character set is [a-zA-Z+-=._:/]. The tag key can be up to 128 characters
    and must not start with aws:. The tag value can be up to 256 characters."""


class ClientcertificatesRequestGenerateClientCertificateDict(TypedDict):
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
