from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TlsConfig(SdkBaseModel):
    insecure_skip_verification: Optional[bool] = Field(default=UNSET, alias="insecureSkipVerification")
    """Specifies whether or not API Gateway skips verification that the certificate for an integration endpoint is
    issued by a supported certificate authority. This isn’t recommended, but it enables you to use certificates that are
    signed by private certificate authorities, or certificates that are self-signed. If enabled, API Gateway still
    performs basic certificate validation, which includes checking the certificate's expiration date, hostname, and
    presence of a root certificate authority. Supported only for HTTP and HTTP_PROXY integrations. Enabling
    insecureSkipVerification isn't recommended, espe"""


class TlsConfigDict(TypedDict):
    insecure_skip_verification: NotRequired[bool]
