from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Cors(SdkBaseModel):
    allow_credentials: Optional[bool] = Field(default=UNSET, alias="AllowCredentials")
    """Specifies whether credentials are included in the CORS request. Supported only for HTTP APIs."""

    allow_headers: Optional[list[str]] = Field(default=UNSET, alias="AllowHeaders")
    """Represents a collection of allowed headers. Supported only for HTTP APIs."""

    allow_methods: Optional[list[str]] = Field(default=UNSET, alias="AllowMethods")
    """Represents a collection of allowed HTTP methods. Supported only for HTTP APIs."""

    allow_origins: Optional[list[str]] = Field(default=UNSET, alias="AllowOrigins")
    """Represents a collection of allowed origins. Supported only for HTTP APIs."""

    expose_headers: Optional[list[str]] = Field(default=UNSET, alias="ExposeHeaders")
    """Represents a collection of exposed headers. Supported only for HTTP APIs."""

    max_age: Optional[int] = Field(default=UNSET, alias="MaxAge")
    """The number of seconds that the browser should cache preflight request results. Supported only for HTTP APIs."""


class CorsDict(TypedDict):
    allow_credentials: NotRequired[bool]
    allow_headers: NotRequired[list[str]]
    allow_methods: NotRequired[list[str]]
    allow_origins: NotRequired[list[str]]
    expose_headers: NotRequired[list[str]]
    max_age: NotRequired[int]
