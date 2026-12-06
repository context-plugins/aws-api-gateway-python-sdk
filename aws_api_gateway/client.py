from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.api_keys_api import ApiKeysApi
from .apis.apimappings import Apimappings
from .apis.apis_api import ApisApi
from .apis.authorizers_api import AuthorizersApi
from .apis.base_path_mappings_api import BasePathMappingsApi
from .apis.cache import Cache
from .apis.clientcertificates_api import ClientcertificatesApi
from .apis.connections import Connections
from .apis.deployments_api import DeploymentsApi
from .apis.documentation import Documentation
from .apis.domain_names_api import DomainNamesApi
from .apis.domainnameaccessassociations_api import DomainnameaccessassociationsApi
from .apis.gateway_responses_api import GatewayResponsesApi
from .apis.integrationresponses import Integrationresponses
from .apis.integrations import Integrations
from .apis.keys import Keys
from .apis.methods import Methods
from .apis.models_api import ModelsApi
from .apis.operations import Operations
from .apis.portalproducts import Portalproducts
from .apis.portals import Portals
from .apis.productpages import Productpages
from .apis.productrestendpointpages import Productrestendpointpages
from .apis.request_validators_api import RequestValidatorsApi
from .apis.resources_api import ResourcesApi
from .apis.responses import Responses
from .apis.rest_apis_api import RestApisApi
from .apis.routeresponses import Routeresponses
from .apis.routes import Routes
from .apis.routingrules import Routingrules
from .apis.sharingpolicy import Sharingpolicy
from .apis.stages_api import StagesApi
from .apis.tags_api import TagsApi
from .apis.usage_plans_api import UsagePlansApi
from .apis.vpclinks_api import VpclinksApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAwsApiGatewayClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AwsApiGatewayClient(BaseAwsApiGatewayClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AwsApiGatewayClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AWS_API_GATEWAY_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def api_keys_api(self) -> ApiKeysApi:
        return ApiKeysApi(self._raw_client, self._server, self._auth)

    @cached_property
    def apimappings(self) -> Apimappings:
        return Apimappings(self._raw_client, self._server, self._auth)

    @cached_property
    def apis_api(self) -> ApisApi:
        return ApisApi(self._raw_client, self._server, self._auth)

    @cached_property
    def authorizers_api(self) -> AuthorizersApi:
        return AuthorizersApi(self._raw_client, self._server, self._auth)

    @cached_property
    def base_path_mappings_api(self) -> BasePathMappingsApi:
        return BasePathMappingsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cache(self) -> Cache:
        return Cache(self._raw_client, self._server, self._auth)

    @cached_property
    def clientcertificates_api(self) -> ClientcertificatesApi:
        return ClientcertificatesApi(self._raw_client, self._server, self._auth)

    @cached_property
    def connections(self) -> Connections:
        return Connections(self._raw_client, self._server, self._auth)

    @cached_property
    def deployments_api(self) -> DeploymentsApi:
        return DeploymentsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def documentation(self) -> Documentation:
        return Documentation(self._raw_client, self._server, self._auth)

    @cached_property
    def domain_names_api(self) -> DomainNamesApi:
        return DomainNamesApi(self._raw_client, self._server, self._auth)

    @cached_property
    def domainnameaccessassociations_api(self) -> DomainnameaccessassociationsApi:
        return DomainnameaccessassociationsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def gateway_responses_api(self) -> GatewayResponsesApi:
        return GatewayResponsesApi(self._raw_client, self._server, self._auth)

    @cached_property
    def integrationresponses(self) -> Integrationresponses:
        return Integrationresponses(self._raw_client, self._server, self._auth)

    @cached_property
    def integrations(self) -> Integrations:
        return Integrations(self._raw_client, self._server, self._auth)

    @cached_property
    def keys(self) -> Keys:
        return Keys(self._raw_client, self._server, self._auth)

    @cached_property
    def methods(self) -> Methods:
        return Methods(self._raw_client, self._server, self._auth)

    @cached_property
    def models_api(self) -> ModelsApi:
        return ModelsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def portalproducts(self) -> Portalproducts:
        return Portalproducts(self._raw_client, self._server, self._auth)

    @cached_property
    def portals(self) -> Portals:
        return Portals(self._raw_client, self._server, self._auth)

    @cached_property
    def productpages(self) -> Productpages:
        return Productpages(self._raw_client, self._server, self._auth)

    @cached_property
    def productrestendpointpages(self) -> Productrestendpointpages:
        return Productrestendpointpages(self._raw_client, self._server, self._auth)

    @cached_property
    def request_validators_api(self) -> RequestValidatorsApi:
        return RequestValidatorsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def resources_api(self) -> ResourcesApi:
        return ResourcesApi(self._raw_client, self._server, self._auth)

    @cached_property
    def responses(self) -> Responses:
        return Responses(self._raw_client, self._server, self._auth)

    @cached_property
    def rest_apis_api(self) -> RestApisApi:
        return RestApisApi(self._raw_client, self._server, self._auth)

    @cached_property
    def routeresponses(self) -> Routeresponses:
        return Routeresponses(self._raw_client, self._server, self._auth)

    @cached_property
    def routes(self) -> Routes:
        return Routes(self._raw_client, self._server, self._auth)

    @cached_property
    def routingrules(self) -> Routingrules:
        return Routingrules(self._raw_client, self._server, self._auth)

    @cached_property
    def sharingpolicy(self) -> Sharingpolicy:
        return Sharingpolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def stages_api(self) -> StagesApi:
        return StagesApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags_api(self) -> TagsApi:
        return TagsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def usage_plans_api(self) -> UsagePlansApi:
        return UsagePlansApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpclinks_api(self) -> VpclinksApi:
        return VpclinksApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AwsApiGatewayClient
