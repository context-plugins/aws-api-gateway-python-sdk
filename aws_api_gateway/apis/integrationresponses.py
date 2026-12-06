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
from ..errors.create_integration_response_error import (
    CreateIntegrationResponseErrorBody,
    create_integration_response_error_mapper,
)
from ..errors.delete_integration_response_error import (
    DeleteIntegrationResponseErrorBody,
    delete_integration_response_error_mapper,
)
from ..errors.get_integration_response_error import (
    GetIntegrationResponseErrorBody,
    get_integration_response_error_mapper,
)
from ..errors.get_integration_responses_error import (
    GetIntegrationResponsesErrorBody,
    get_integration_responses_error_mapper,
)
from ..errors.update_integration_response_error import (
    UpdateIntegrationResponseErrorBody,
    update_integration_response_error_mapper,
)
from ..models.create_integration_response_response import CreateIntegrationResponseResponse
from ..models.get_integration_response_response import GetIntegrationResponseResponse
from ..models.get_integration_responses_response import GetIntegrationResponsesResponse
from ..models.update_integration_response_response import UpdateIntegrationResponseResponse
from ..models.v2_apis_integrations_integrationresponses_integration_response_id_request import (
    V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest,
    V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict,
)
from ..models.v2_apis_integrations_integrationresponses_request import (
    V2ApisIntegrationsIntegrationresponsesRequest,
    V2ApisIntegrationsIntegrationresponsesRequestDict,
)
from ..server.server import Server


class Integrationresponses:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IntegrationresponsesWithRawResponse(client, server, auth)

    def create_integration_response(
        self,
        api_id: str,
        integration_id: str,
        *,
        body: (
            V2ApisIntegrationsIntegrationresponsesRequest | V2ApisIntegrationsIntegrationresponsesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIntegrationResponseResponse:
        """Creates an IntegrationResponses.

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
            self._with_raw_response.create_integration_response(
                api_id, integration_id, body=body, request_options=request_options
            ),
        )

    def delete_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_integration_response(
                api_id, integration_id, integration_response_id, request_options=request_options
            ),
        )

    def get_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIntegrationResponseResponse:
        """Gets an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_integration_response(
                api_id, integration_id, integration_response_id, request_options=request_options
            ),
        )

    def get_integration_responses(
        self,
        api_id: str,
        integration_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIntegrationResponsesResponse:
        """Gets the IntegrationResponses for an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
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
            self._with_raw_response.get_integration_responses(
                api_id, integration_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        body: (
            V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest
            | V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIntegrationResponseResponse:
        """Updates an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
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
            self._with_raw_response.update_integration_response(
                api_id, integration_id, integration_response_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IntegrationresponsesWithRawResponse:
        return self._with_raw_response


class AsyncIntegrationresponses:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIntegrationresponsesWithRawResponse(client, server, auth)

    async def create_integration_response(
        self,
        api_id: str,
        integration_id: str,
        *,
        body: (
            V2ApisIntegrationsIntegrationresponsesRequest | V2ApisIntegrationsIntegrationresponsesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIntegrationResponseResponse:
        """Creates an IntegrationResponses.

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
            await self._with_raw_response.create_integration_response(
                api_id, integration_id, body=body, request_options=request_options
            ),
        )

    async def delete_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_integration_response(
                api_id, integration_id, integration_response_id, request_options=request_options
            ),
        )

    async def get_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIntegrationResponseResponse:
        """Gets an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_integration_response(
                api_id, integration_id, integration_response_id, request_options=request_options
            ),
        )

    async def get_integration_responses(
        self,
        api_id: str,
        integration_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIntegrationResponsesResponse:
        """Gets the IntegrationResponses for an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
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
            await self._with_raw_response.get_integration_responses(
                api_id, integration_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        body: (
            V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest
            | V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIntegrationResponseResponse:
        """Updates an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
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
            await self._with_raw_response.update_integration_response(
                api_id, integration_id, integration_response_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIntegrationresponsesWithRawResponse:
        return self._with_raw_response


class IntegrationresponsesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_integration_response(
        self,
        api_id: str,
        integration_id: str,
        *,
        body: (
            V2ApisIntegrationsIntegrationresponsesRequest | V2ApisIntegrationsIntegrationresponsesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntegrationResponseResponse, CreateIntegrationResponseErrorBody]:
        """Creates an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses"),
            path_params=[param[str]("ApiId", api_id), param[str]("IntegrationId", integration_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ApisIntegrationsIntegrationresponsesRequest | V2ApisIntegrationsIntegrationresponsesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIntegrationResponseResponse],
            error_mapper=create_integration_response_error_mapper,
            request_options=request_options,
        )

    def delete_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteIntegrationResponseErrorBody]:
        """Deletes an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}"
            ),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("IntegrationId", integration_id),
                param[str]("IntegrationResponseId", integration_response_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_integration_response_error_mapper,
            request_options=request_options,
        )

    def get_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntegrationResponseResponse, GetIntegrationResponseErrorBody]:
        """Gets an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}"
            ),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("IntegrationId", integration_id),
                param[str]("IntegrationResponseId", integration_response_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIntegrationResponseResponse],
            error_mapper=get_integration_response_error_mapper,
            request_options=request_options,
        )

    def get_integration_responses(
        self,
        api_id: str,
        integration_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntegrationResponsesResponse, GetIntegrationResponsesErrorBody]:
        """Gets the IntegrationResponses for an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses"),
            path_params=[param[str]("ApiId", api_id), param[str]("IntegrationId", integration_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIntegrationResponsesResponse],
            error_mapper=get_integration_responses_error_mapper,
            request_options=request_options,
        )

    def update_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        body: (
            V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest
            | V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIntegrationResponseResponse, UpdateIntegrationResponseErrorBody]:
        """Updates an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}"
            ),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("IntegrationId", integration_id),
                param[str]("IntegrationResponseId", integration_response_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest
                    | V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIntegrationResponseResponse],
            error_mapper=update_integration_response_error_mapper,
            request_options=request_options,
        )


class AsyncIntegrationresponsesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_integration_response(
        self,
        api_id: str,
        integration_id: str,
        *,
        body: (
            V2ApisIntegrationsIntegrationresponsesRequest | V2ApisIntegrationsIntegrationresponsesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntegrationResponseResponse, CreateIntegrationResponseErrorBody]:
        """Creates an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses"),
            path_params=[param[str]("ApiId", api_id), param[str]("IntegrationId", integration_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ApisIntegrationsIntegrationresponsesRequest | V2ApisIntegrationsIntegrationresponsesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIntegrationResponseResponse],
            error_mapper=create_integration_response_error_mapper,
            request_options=request_options,
        )

    async def delete_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteIntegrationResponseErrorBody]:
        """Deletes an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}"
            ),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("IntegrationId", integration_id),
                param[str]("IntegrationResponseId", integration_response_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_integration_response_error_mapper,
            request_options=request_options,
        )

    async def get_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntegrationResponseResponse, GetIntegrationResponseErrorBody]:
        """Gets an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}"
            ),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("IntegrationId", integration_id),
                param[str]("IntegrationResponseId", integration_response_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIntegrationResponseResponse],
            error_mapper=get_integration_response_error_mapper,
            request_options=request_options,
        )

    async def get_integration_responses(
        self,
        api_id: str,
        integration_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntegrationResponsesResponse, GetIntegrationResponsesErrorBody]:
        """Gets the IntegrationResponses for an Integration.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses"),
            path_params=[param[str]("ApiId", api_id), param[str]("IntegrationId", integration_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIntegrationResponsesResponse],
            error_mapper=get_integration_responses_error_mapper,
            request_options=request_options,
        )

    async def update_integration_response(
        self,
        api_id: str,
        integration_id: str,
        integration_response_id: str,
        *,
        body: (
            V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest
            | V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIntegrationResponseResponse, UpdateIntegrationResponseErrorBody]:
        """Updates an IntegrationResponses.

        Args:
            api_id: The API identifier.
            integration_id: The integration ID.
            integration_response_id: The integration response ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}"
            ),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("IntegrationId", integration_id),
                param[str]("IntegrationResponseId", integration_response_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest
                    | V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIntegrationResponseResponse],
            error_mapper=update_integration_response_error_mapper,
            request_options=request_options,
        )
