from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.api_keys_api import AsyncApiKeysApi
from .apis.apimappings import AsyncApimappings
from .apis.apis_api import AsyncApisApi
from .apis.authorizers_api import AsyncAuthorizersApi
from .apis.base_path_mappings_api import AsyncBasePathMappingsApi
from .apis.cache import AsyncCache
from .apis.clientcertificates_api import AsyncClientcertificatesApi
from .apis.connections import AsyncConnections
from .apis.deployments_api import AsyncDeploymentsApi
from .apis.documentation import AsyncDocumentation
from .apis.domain_names_api import AsyncDomainNamesApi
from .apis.domainnameaccessassociations_api import AsyncDomainnameaccessassociationsApi
from .apis.gateway_responses_api import AsyncGatewayResponsesApi
from .apis.integrationresponses import AsyncIntegrationresponses
from .apis.integrations import AsyncIntegrations
from .apis.keys import AsyncKeys
from .apis.methods import AsyncMethods
from .apis.models_api import AsyncModelsApi
from .apis.operations import AsyncOperations
from .apis.portalproducts import AsyncPortalproducts
from .apis.portals import AsyncPortals
from .apis.productpages import AsyncProductpages
from .apis.productrestendpointpages import AsyncProductrestendpointpages
from .apis.request_validators_api import AsyncRequestValidatorsApi
from .apis.resources_api import AsyncResourcesApi
from .apis.responses import AsyncResponses
from .apis.rest_apis_api import AsyncRestApisApi
from .apis.routeresponses import AsyncRouteresponses
from .apis.routes import AsyncRoutes
from .apis.routingrules import AsyncRoutingrules
from .apis.sharingpolicy import AsyncSharingpolicy
from .apis.stages_api import AsyncStagesApi
from .apis.tags_api import AsyncTagsApi
from .apis.usage_plans_api import AsyncUsagePlansApi
from .apis.vpclinks_api import AsyncVpclinksApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAwsApiGatewayClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAwsApiGatewayClient(BaseAwsApiGatewayClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def api_keys_api(self) -> AsyncApiKeysApi:
        return AsyncApiKeysApi(self._raw_client, self._server, self._auth)

    @cached_property
    def apimappings(self) -> AsyncApimappings:
        return AsyncApimappings(self._raw_client, self._server, self._auth)

    @cached_property
    def apis_api(self) -> AsyncApisApi:
        return AsyncApisApi(self._raw_client, self._server, self._auth)

    @cached_property
    def authorizers_api(self) -> AsyncAuthorizersApi:
        return AsyncAuthorizersApi(self._raw_client, self._server, self._auth)

    @cached_property
    def base_path_mappings_api(self) -> AsyncBasePathMappingsApi:
        return AsyncBasePathMappingsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cache(self) -> AsyncCache:
        return AsyncCache(self._raw_client, self._server, self._auth)

    @cached_property
    def clientcertificates_api(self) -> AsyncClientcertificatesApi:
        return AsyncClientcertificatesApi(self._raw_client, self._server, self._auth)

    @cached_property
    def connections(self) -> AsyncConnections:
        return AsyncConnections(self._raw_client, self._server, self._auth)

    @cached_property
    def deployments_api(self) -> AsyncDeploymentsApi:
        return AsyncDeploymentsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def documentation(self) -> AsyncDocumentation:
        return AsyncDocumentation(self._raw_client, self._server, self._auth)

    @cached_property
    def domain_names_api(self) -> AsyncDomainNamesApi:
        return AsyncDomainNamesApi(self._raw_client, self._server, self._auth)

    @cached_property
    def domainnameaccessassociations_api(self) -> AsyncDomainnameaccessassociationsApi:
        return AsyncDomainnameaccessassociationsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def gateway_responses_api(self) -> AsyncGatewayResponsesApi:
        return AsyncGatewayResponsesApi(self._raw_client, self._server, self._auth)

    @cached_property
    def integrationresponses(self) -> AsyncIntegrationresponses:
        return AsyncIntegrationresponses(self._raw_client, self._server, self._auth)

    @cached_property
    def integrations(self) -> AsyncIntegrations:
        return AsyncIntegrations(self._raw_client, self._server, self._auth)

    @cached_property
    def keys(self) -> AsyncKeys:
        return AsyncKeys(self._raw_client, self._server, self._auth)

    @cached_property
    def methods(self) -> AsyncMethods:
        return AsyncMethods(self._raw_client, self._server, self._auth)

    @cached_property
    def models_api(self) -> AsyncModelsApi:
        return AsyncModelsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def portalproducts(self) -> AsyncPortalproducts:
        return AsyncPortalproducts(self._raw_client, self._server, self._auth)

    @cached_property
    def portals(self) -> AsyncPortals:
        return AsyncPortals(self._raw_client, self._server, self._auth)

    @cached_property
    def productpages(self) -> AsyncProductpages:
        return AsyncProductpages(self._raw_client, self._server, self._auth)

    @cached_property
    def productrestendpointpages(self) -> AsyncProductrestendpointpages:
        return AsyncProductrestendpointpages(self._raw_client, self._server, self._auth)

    @cached_property
    def request_validators_api(self) -> AsyncRequestValidatorsApi:
        return AsyncRequestValidatorsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def resources_api(self) -> AsyncResourcesApi:
        return AsyncResourcesApi(self._raw_client, self._server, self._auth)

    @cached_property
    def responses(self) -> AsyncResponses:
        return AsyncResponses(self._raw_client, self._server, self._auth)

    @cached_property
    def rest_apis_api(self) -> AsyncRestApisApi:
        return AsyncRestApisApi(self._raw_client, self._server, self._auth)

    @cached_property
    def routeresponses(self) -> AsyncRouteresponses:
        return AsyncRouteresponses(self._raw_client, self._server, self._auth)

    @cached_property
    def routes(self) -> AsyncRoutes:
        return AsyncRoutes(self._raw_client, self._server, self._auth)

    @cached_property
    def routingrules(self) -> AsyncRoutingrules:
        return AsyncRoutingrules(self._raw_client, self._server, self._auth)

    @cached_property
    def sharingpolicy(self) -> AsyncSharingpolicy:
        return AsyncSharingpolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def stages_api(self) -> AsyncStagesApi:
        return AsyncStagesApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags_api(self) -> AsyncTagsApi:
        return AsyncTagsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def usage_plans_api(self) -> AsyncUsagePlansApi:
        return AsyncUsagePlansApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vpclinks_api(self) -> AsyncVpclinksApi:
        return AsyncVpclinksApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAwsApiGatewayClient
