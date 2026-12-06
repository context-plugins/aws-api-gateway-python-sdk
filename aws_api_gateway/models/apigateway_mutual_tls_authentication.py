from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApigatewayMutualTlsAuthentication(SdkBaseModel):
    truststore_uri: Optional[str] = Field(default=UNSET, alias="TruststoreUri")
    """An Amazon S3 URL that specifies the truststore for mutual TLS authentication, for example,
    s3://bucket-name/key-name. The truststore can contain certificates from public or private certificate authorities.
    To update the truststore, upload a new version to S3, and then update your custom domain name to use the new
    version. To update the truststore, you must have permissions to access the S3 object."""

    truststore_version: Optional[str] = Field(default=UNSET, alias="TruststoreVersion")
    """The version of the S3 object that contains your truststore. To specify a version, you must have versioning
    enabled for the S3 bucket."""

    truststore_warnings: Optional[list[str]] = Field(default=UNSET, alias="TruststoreWarnings")
    """A list of warnings that API Gateway returns while processing your truststore. Invalid certificates produce
    warnings. Mutual TLS is still enabled, but some clients might not be able to access your API. To resolve warnings,
    upload a new truststore to S3, and then update you domain name to use the new version."""


class ApigatewayMutualTlsAuthenticationDict(TypedDict):
    truststore_uri: NotRequired[str]
    truststore_version: NotRequired[str]
    truststore_warnings: NotRequired[list[str]]
