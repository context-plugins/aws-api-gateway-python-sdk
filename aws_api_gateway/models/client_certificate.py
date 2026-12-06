from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ClientCertificate(SdkBaseModel):
    client_certificate_id: Optional[str] = Field(default=UNSET, alias="clientCertificateId")
    """The identifier of the client certificate."""

    description: Optional[str] = UNSET
    """The description of the client certificate."""

    pem_encoded_certificate: Optional[str] = Field(default=UNSET, alias="pemEncodedCertificate")
    """The PEM-encoded public key of the client certificate, which can be used to configure certificate authentication
    in the integration endpoint ."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdDate")
    """The timestamp when the client certificate was created."""

    expiration_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expirationDate")
    """The timestamp when the client certificate will expire."""

    tags: Optional[dict[str, str]] = UNSET
    """The collection of tags. Each tag element is associated with a given resource."""


class ClientCertificateDict(TypedDict):
    client_certificate_id: NotRequired[str]
    description: NotRequired[str]
    pem_encoded_certificate: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    expiration_date: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
