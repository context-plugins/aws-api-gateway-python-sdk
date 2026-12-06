from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_integration_error import CreateIntegrationErrorBody, create_integration_error_mapper
from ..errors.delete_integration_amazon_api_gateway_integrations_api_error import (
    DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody,
    delete_integration_amazon_api_gateway_integrations_api_error_mapper,
)
from ..errors.delete_integration_error import DeleteIntegrationErrorBody, delete_integration_error_mapper
from ..errors.delete_integration_response2_error import (
    DeleteIntegrationResponse2ErrorBody,
    delete_integration_response2_error_mapper,
)
from ..errors.get_integration_amazon_api_gateway_integrations_api_error import (
    GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody,
    get_integration_amazon_api_gateway_integrations_api_error_mapper,
)
from ..errors.get_integration_error import GetIntegrationErrorBody, get_integration_error_mapper
from ..errors.get_integration_response2_error import (
    GetIntegrationResponse2ErrorBody,
    get_integration_response2_error_mapper,
)
from ..errors.get_integrations_error import GetIntegrationsErrorBody, get_integrations_error_mapper
from ..errors.put_integration_error import PutIntegrationErrorBody, put_integration_error_mapper
from ..errors.put_integration_response_error import (
    PutIntegrationResponseErrorBody,
    put_integration_response_error_mapper,
)
from ..errors.update_integration_amazon_api_gateway_integrations_api_error import (
    UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody,
    update_integration_amazon_api_gateway_integrations_api_error_mapper,
)
from ..errors.update_integration_error import UpdateIntegrationErrorBody, update_integration_error_mapper
from ..errors.update_integration_response2_error import (
    UpdateIntegrationResponse2ErrorBody,
    update_integration_response2_error_mapper,
)
from ..models.create_integration_result import CreateIntegrationResult
from ..models.get_integration_result import GetIntegrationResult
from ..models.get_integrations_response import GetIntegrationsResponse
from ..models.integration import Integration
from ..models.integration_response import IntegrationResponse
from ..models.restapis_resources_methods_http_method_integration_request import (
    RestapisResourcesMethodsHttpMethodIntegrationRequest,
    RestapisResourcesMethodsHttpMethodIntegrationRequestDict,
)
from ..models.restapis_resources_methods_http_method_integration_request_update_integration import (
    RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration,
    RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict,
)
from ..models.restapis_resources_methods_http_method_integration_responses_status_code_request import (
    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest,
    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict,
)
from ..models.restapis_resources_methods_http_method_integration_responses_status_code_request_variant_sxpihd import (
    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd,
    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict,
)
from ..models.update_integration_result import UpdateIntegrationResult
from ..models.v2_apis_integrations_request import V2ApisIntegrationsRequest, V2ApisIntegrationsRequestDict
from ..models.v2_apis_integrations_request_update_integration import (
    V2ApisIntegrationsRequestUpdateIntegration,
    V2ApisIntegrationsRequestUpdateIntegrationDict,
)
from ..server.server import Server


class Integrations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IntegrationsWithRawResponse(client, server, auth)

    def create_integration(
        self,
        api_id: str,
        *,
        body: V2ApisIntegrationsRequest | V2ApisIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIntegrationResult:
        """Creates an Integration.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.create_integration(api_id, body=body, request_options=request_options))

    def delete_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Represents a delete integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a delete integration request's resource identifier.
            http_method: Specifies a delete integration request's HTTP method.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_integration(
                rest_api_id, resource_id, http_method, request_options=request_options
            ),
        )

    def delete_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Represents a delete integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a delete integration response request's resource identifier.
            http_method: Specifies a delete integration response request's HTTP method.
            status_code: Specifies a delete integration response request's status code.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_integration_response2(
                rest_api_id, resource_id, http_method, status_code, request_options=request_options
            ),
        )

    def delete_integration_amazon_api_gateway_integrations_api(
        self, api_id: str, integration_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_integration_amazon_api_gateway_integrations_api(
                api_id, integration_id, request_options=request_options
            ),
        )

    def get_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Integration:
        """Get the integration settings.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a get integration request's resource identifier
            http_method: Specifies a get integration request's HTTP method.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_integration(
                rest_api_id, resource_id, http_method, request_options=request_options
            ),
        )

    def get_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IntegrationResponse:
        """Represents a get integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a get integration response request's resource identifier.
            http_method: Specifies a get integration response request's HTTP method.
            status_code: Specifies a get integration response request's status code.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_integration_response2(
                rest_api_id, resource_id, http_method, status_code, request_options=request_options
            ),
        )

    def get_integration_amazon_api_gateway_integrations_api(
        self, api_id: str, integration_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIntegrationResult:
        """Gets an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_integration_amazon_api_gateway_integrations_api(
                api_id, integration_id, request_options=request_options
            ),
        )

    def get_integrations(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIntegrationsResponse:
        """Gets the Integrations for an API.

        Args:
            api_id: The API identifier.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_integrations(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def put_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationRequest
            | RestapisResourcesMethodsHttpMethodIntegrationRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Integration:
        """Sets up a method's integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a put integration request's resource ID.
            http_method: Specifies the HTTP method for the integration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.put_integration(
                rest_api_id, resource_id, http_method, body=body, request_options=request_options
            ),
        )

    def put_integration_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest
            | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IntegrationResponse:
        """Represents a put integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a put integration response request's resource identifier.
            http_method: Specifies a put integration response request's HTTP method.
            status_code: Specifies the status code that is used to map the integration response to an existing
                MethodResponse.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.put_integration_response(
                rest_api_id, resource_id, http_method, status_code, body=body, request_options=request_options
            ),
        )

    def update_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration
            | RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Integration:
        """Represents an update integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Represents an update integration request's resource identifier.
            http_method: Represents an update integration request's HTTP method.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.update_integration(
                rest_api_id, resource_id, http_method, body=body, request_options=request_options
            ),
        )

    def update_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd
            | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IntegrationResponse:
        """Represents an update integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies an update integration response request's resource identifier.
            http_method: Specifies an update integration response request's HTTP method.
            status_code: Specifies an update integration response request's status code.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.update_integration_response2(
                rest_api_id, resource_id, http_method, status_code, body=body, request_options=request_options
            ),
        )

    def update_integration_amazon_api_gateway_integrations_api(
        self,
        api_id: str,
        integration_id: str,
        *,
        body: V2ApisIntegrationsRequestUpdateIntegration | V2ApisIntegrationsRequestUpdateIntegrationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIntegrationResult:
        """Updates an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.update_integration_amazon_api_gateway_integrations_api(
                api_id, integration_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IntegrationsWithRawResponse:
        return self._with_raw_response


class AsyncIntegrations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIntegrationsWithRawResponse(client, server, auth)

    async def create_integration(
        self,
        api_id: str,
        *,
        body: V2ApisIntegrationsRequest | V2ApisIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIntegrationResult:
        """Creates an Integration.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_integration(api_id, body=body, request_options=request_options)
        )

    async def delete_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Represents a delete integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a delete integration request's resource identifier.
            http_method: Specifies a delete integration request's HTTP method.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_integration(
                rest_api_id, resource_id, http_method, request_options=request_options
            ),
        )

    async def delete_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Represents a delete integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a delete integration response request's resource identifier.
            http_method: Specifies a delete integration response request's HTTP method.
            status_code: Specifies a delete integration response request's status code.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_integration_response2(
                rest_api_id, resource_id, http_method, status_code, request_options=request_options
            ),
        )

    async def delete_integration_amazon_api_gateway_integrations_api(
        self, api_id: str, integration_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_integration_amazon_api_gateway_integrations_api(
                api_id, integration_id, request_options=request_options
            ),
        )

    async def get_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Integration:
        """Get the integration settings.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a get integration request's resource identifier
            http_method: Specifies a get integration request's HTTP method.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_integration(
                rest_api_id, resource_id, http_method, request_options=request_options
            ),
        )

    async def get_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IntegrationResponse:
        """Represents a get integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a get integration response request's resource identifier.
            http_method: Specifies a get integration response request's HTTP method.
            status_code: Specifies a get integration response request's status code.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_integration_response2(
                rest_api_id, resource_id, http_method, status_code, request_options=request_options
            ),
        )

    async def get_integration_amazon_api_gateway_integrations_api(
        self, api_id: str, integration_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIntegrationResult:
        """Gets an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_integration_amazon_api_gateway_integrations_api(
                api_id, integration_id, request_options=request_options
            ),
        )

    async def get_integrations(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIntegrationsResponse:
        """Gets the Integrations for an API.

        Args:
            api_id: The API identifier.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_integrations(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def put_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationRequest
            | RestapisResourcesMethodsHttpMethodIntegrationRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Integration:
        """Sets up a method's integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a put integration request's resource ID.
            http_method: Specifies the HTTP method for the integration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_integration(
                rest_api_id, resource_id, http_method, body=body, request_options=request_options
            ),
        )

    async def put_integration_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest
            | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IntegrationResponse:
        """Represents a put integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a put integration response request's resource identifier.
            http_method: Specifies a put integration response request's HTTP method.
            status_code: Specifies the status code that is used to map the integration response to an existing
                MethodResponse.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_integration_response(
                rest_api_id, resource_id, http_method, status_code, body=body, request_options=request_options
            ),
        )

    async def update_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration
            | RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Integration:
        """Represents an update integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Represents an update integration request's resource identifier.
            http_method: Represents an update integration request's HTTP method.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_integration(
                rest_api_id, resource_id, http_method, body=body, request_options=request_options
            ),
        )

    async def update_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd
            | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IntegrationResponse:
        """Represents an update integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies an update integration response request's resource identifier.
            http_method: Specifies an update integration response request's HTTP method.
            status_code: Specifies an update integration response request's status code.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_integration_response2(
                rest_api_id, resource_id, http_method, status_code, body=body, request_options=request_options
            ),
        )

    async def update_integration_amazon_api_gateway_integrations_api(
        self,
        api_id: str,
        integration_id: str,
        *,
        body: V2ApisIntegrationsRequestUpdateIntegration | V2ApisIntegrationsRequestUpdateIntegrationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIntegrationResult:
        """Updates an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_integration_amazon_api_gateway_integrations_api(
                api_id, integration_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIntegrationsWithRawResponse:
        return self._with_raw_response


class IntegrationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_integration(
        self,
        api_id: str,
        *,
        body: V2ApisIntegrationsRequest | V2ApisIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntegrationResult, CreateIntegrationErrorBody]:
        """Creates an Integration.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisIntegrationsRequest | V2ApisIntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIntegrationResult],
            error_mapper=create_integration_error_mapper,
            request_options=request_options,
        )

    def delete_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteIntegrationErrorBody]:
        """Represents a delete integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a delete integration request's resource identifier.
            http_method: Specifies a delete integration request's HTTP method.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_integration_error_mapper,
            request_options=request_options,
        )

    def delete_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteIntegrationResponse2ErrorBody]:
        """Represents a delete integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a delete integration response request's resource identifier.
            http_method: Specifies a delete integration response request's HTTP method.
            status_code: Specifies a delete integration response request's status code.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_integration_response2_error_mapper,
            request_options=request_options,
        )

    def delete_integration_amazon_api_gateway_integrations_api(
        self, api_id: str, integration_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody]:
        """Deletes an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations/{IntegrationId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("IntegrationId", integration_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_integration_amazon_api_gateway_integrations_api_error_mapper,
            request_options=request_options,
        )

    def get_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Integration, GetIntegrationErrorBody]:
        """Get the integration settings.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a get integration request's resource identifier
            http_method: Specifies a get integration request's HTTP method.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Integration],
            error_mapper=get_integration_error_mapper,
            request_options=request_options,
        )

    def get_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationResponse, GetIntegrationResponse2ErrorBody]:
        """Represents a get integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a get integration response request's resource identifier.
            http_method: Specifies a get integration response request's HTTP method.
            status_code: Specifies a get integration response request's status code.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[IntegrationResponse],
            error_mapper=get_integration_response2_error_mapper,
            request_options=request_options,
        )

    def get_integration_amazon_api_gateway_integrations_api(
        self, api_id: str, integration_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIntegrationResult, GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody]:
        """Gets an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations/{IntegrationId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("IntegrationId", integration_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIntegrationResult],
            error_mapper=get_integration_amazon_api_gateway_integrations_api_error_mapper,
            request_options=request_options,
        )

    def get_integrations(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntegrationsResponse, GetIntegrationsErrorBody]:
        """Gets the Integrations for an API.

        Args:
            api_id: The API identifier.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIntegrationsResponse],
            error_mapper=get_integrations_error_mapper,
            request_options=request_options,
        )

    def put_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationRequest
            | RestapisResourcesMethodsHttpMethodIntegrationRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Integration, PutIntegrationErrorBody]:
        """Sets up a method's integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a put integration request's resource ID.
            http_method: Specifies the HTTP method for the integration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodIntegrationRequest
                    | RestapisResourcesMethodsHttpMethodIntegrationRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Integration],
            error_mapper=put_integration_error_mapper,
            request_options=request_options,
        )

    def put_integration_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest
            | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationResponse, PutIntegrationResponseErrorBody]:
        """Represents a put integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a put integration response request's resource identifier.
            http_method: Specifies a put integration response request's HTTP method.
            status_code: Specifies the status code that is used to map the integration response to an existing
                MethodResponse.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest
                    | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[IntegrationResponse],
            error_mapper=put_integration_response_error_mapper,
            request_options=request_options,
        )

    def update_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration
            | RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Integration, UpdateIntegrationErrorBody]:
        """Represents an update integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Represents an update integration request's resource identifier.
            http_method: Represents an update integration request's HTTP method.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration
                    | RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Integration],
            error_mapper=update_integration_error_mapper,
            request_options=request_options,
        )

    def update_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd
            | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationResponse, UpdateIntegrationResponse2ErrorBody]:
        """Represents an update integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies an update integration response request's resource identifier.
            http_method: Specifies an update integration response request's HTTP method.
            status_code: Specifies an update integration response request's status code.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd
                    | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[IntegrationResponse],
            error_mapper=update_integration_response2_error_mapper,
            request_options=request_options,
        )

    def update_integration_amazon_api_gateway_integrations_api(
        self,
        api_id: str,
        integration_id: str,
        *,
        body: V2ApisIntegrationsRequestUpdateIntegration | V2ApisIntegrationsRequestUpdateIntegrationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIntegrationResult, UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody]:
        """Updates an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations/{IntegrationId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("IntegrationId", integration_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ApisIntegrationsRequestUpdateIntegration | V2ApisIntegrationsRequestUpdateIntegrationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIntegrationResult],
            error_mapper=update_integration_amazon_api_gateway_integrations_api_error_mapper,
            request_options=request_options,
        )


class AsyncIntegrationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_integration(
        self,
        api_id: str,
        *,
        body: V2ApisIntegrationsRequest | V2ApisIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntegrationResult, CreateIntegrationErrorBody]:
        """Creates an Integration.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisIntegrationsRequest | V2ApisIntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIntegrationResult],
            error_mapper=create_integration_error_mapper,
            request_options=request_options,
        )

    async def delete_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteIntegrationErrorBody]:
        """Represents a delete integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a delete integration request's resource identifier.
            http_method: Specifies a delete integration request's HTTP method.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_integration_error_mapper,
            request_options=request_options,
        )

    async def delete_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteIntegrationResponse2ErrorBody]:
        """Represents a delete integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a delete integration response request's resource identifier.
            http_method: Specifies a delete integration response request's HTTP method.
            status_code: Specifies a delete integration response request's status code.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_integration_response2_error_mapper,
            request_options=request_options,
        )

    async def delete_integration_amazon_api_gateway_integrations_api(
        self, api_id: str, integration_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody]:
        """Deletes an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations/{IntegrationId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("IntegrationId", integration_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_integration_amazon_api_gateway_integrations_api_error_mapper,
            request_options=request_options,
        )

    async def get_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Integration, GetIntegrationErrorBody]:
        """Get the integration settings.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a get integration request's resource identifier
            http_method: Specifies a get integration request's HTTP method.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Integration],
            error_mapper=get_integration_error_mapper,
            request_options=request_options,
        )

    async def get_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationResponse, GetIntegrationResponse2ErrorBody]:
        """Represents a get integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a get integration response request's resource identifier.
            http_method: Specifies a get integration response request's HTTP method.
            status_code: Specifies a get integration response request's status code.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[IntegrationResponse],
            error_mapper=get_integration_response2_error_mapper,
            request_options=request_options,
        )

    async def get_integration_amazon_api_gateway_integrations_api(
        self, api_id: str, integration_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIntegrationResult, GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody]:
        """Gets an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations/{IntegrationId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("IntegrationId", integration_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIntegrationResult],
            error_mapper=get_integration_amazon_api_gateway_integrations_api_error_mapper,
            request_options=request_options,
        )

    async def get_integrations(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntegrationsResponse, GetIntegrationsErrorBody]:
        """Gets the Integrations for an API.

        Args:
            api_id: The API identifier.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIntegrationsResponse],
            error_mapper=get_integrations_error_mapper,
            request_options=request_options,
        )

    async def put_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationRequest
            | RestapisResourcesMethodsHttpMethodIntegrationRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Integration, PutIntegrationErrorBody]:
        """Sets up a method's integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a put integration request's resource ID.
            http_method: Specifies the HTTP method for the integration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodIntegrationRequest
                    | RestapisResourcesMethodsHttpMethodIntegrationRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Integration],
            error_mapper=put_integration_error_mapper,
            request_options=request_options,
        )

    async def put_integration_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest
            | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationResponse, PutIntegrationResponseErrorBody]:
        """Represents a put integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a put integration response request's resource identifier.
            http_method: Specifies a put integration response request's HTTP method.
            status_code: Specifies the status code that is used to map the integration response to an existing
                MethodResponse.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest
                    | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[IntegrationResponse],
            error_mapper=put_integration_response_error_mapper,
            request_options=request_options,
        )

    async def update_integration(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration
            | RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Integration, UpdateIntegrationErrorBody]:
        """Represents an update integration.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Represents an update integration request's resource identifier.
            http_method: Represents an update integration request's HTTP method.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration
                    | RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Integration],
            error_mapper=update_integration_error_mapper,
            request_options=request_options,
        )

    async def update_integration_response2(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd
            | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IntegrationResponse, UpdateIntegrationResponse2ErrorBody]:
        """Represents an update integration response.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies an update integration response request's resource identifier.
            http_method: Specifies an update integration response request's HTTP method.
            status_code: Specifies an update integration response request's status code.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd
                    | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[IntegrationResponse],
            error_mapper=update_integration_response2_error_mapper,
            request_options=request_options,
        )

    async def update_integration_amazon_api_gateway_integrations_api(
        self,
        api_id: str,
        integration_id: str,
        *,
        body: V2ApisIntegrationsRequestUpdateIntegration | V2ApisIntegrationsRequestUpdateIntegrationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIntegrationResult, UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody]:
        """Updates an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations/{IntegrationId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("IntegrationId", integration_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ApisIntegrationsRequestUpdateIntegration | V2ApisIntegrationsRequestUpdateIntegrationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIntegrationResult],
            error_mapper=update_integration_amazon_api_gateway_integrations_api_error_mapper,
            request_options=request_options,
        )
