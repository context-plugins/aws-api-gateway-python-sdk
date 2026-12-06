from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcmManaged(SdkBaseModel):
    certificate_arn: str = Field(alias="CertificateArn")
    """The certificate ARN."""

    domain_name: str = Field(alias="DomainName")
    """The domain name."""


class AcmManagedDict(TypedDict):
    certificate_arn: str
    domain_name: str
