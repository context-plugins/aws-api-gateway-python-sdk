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
from ..errors.create_route_response_error import CreateRouteResponseErrorBody, create_route_response_error_mapper
from ..errors.delete_route_response_error import DeleteRouteResponseErrorBody, delete_route_response_error_mapper
from ..errors.get_route_response_error import GetRouteResponseErrorBody, get_route_response_error_mapper
from ..errors.get_route_responses_error import GetRouteResponsesErrorBody, get_route_responses_error_mapper
from ..errors.update_route_response_error import UpdateRouteResponseErrorBody, update_route_response_error_mapper
from ..models.create_route_response_response import CreateRouteResponseResponse
from ..models.get_route_response_response import GetRouteResponseResponse
from ..models.get_route_responses_response import GetRouteResponsesResponse
from ..models.update_route_response_response import UpdateRouteResponseResponse
from ..models.v2_apis_routes_routeresponses_request import (
    V2ApisRoutesRouteresponsesRequest,
    V2ApisRoutesRouteresponsesRequestDict,
)
from ..models.v2_apis_routes_routeresponses_route_response_id_request import (
    V2ApisRoutesRouteresponsesRouteResponseIdRequest,
    V2ApisRoutesRouteresponsesRouteResponseIdRequestDict,
)
from ..server.server import Server


class Routeresponses:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RouteresponsesWithRawResponse(client, server, auth)

    def create_route_response(
        self,
        api_id: str,
        route_id: str,
        *,
        body: V2ApisRoutesRouteresponsesRequest | V2ApisRoutesRouteresponsesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRouteResponseResponse:
        """Creates a RouteResponse for a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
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
            self._with_raw_response.create_route_response(api_id, route_id, body=body, request_options=request_options)
        )

    def delete_route_response(
        self, api_id: str, route_id: str, route_response_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_route_response(
                api_id, route_id, route_response_id, request_options=request_options
            ),
        )

    def get_route_response(
        self, api_id: str, route_id: str, route_response_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRouteResponseResponse:
        """Gets a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_route_response(
                api_id, route_id, route_response_id, request_options=request_options
            ),
        )

    def get_route_responses(
        self,
        api_id: str,
        route_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRouteResponsesResponse:
        """Gets the RouteResponses for a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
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
            self._with_raw_response.get_route_responses(
                api_id, route_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_route_response(
        self,
        api_id: str,
        route_id: str,
        route_response_id: str,
        *,
        body: (
            V2ApisRoutesRouteresponsesRouteResponseIdRequest
            | V2ApisRoutesRouteresponsesRouteResponseIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRouteResponseResponse:
        """Updates a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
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
            self._with_raw_response.update_route_response(
                api_id, route_id, route_response_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RouteresponsesWithRawResponse:
        return self._with_raw_response


class AsyncRouteresponses:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRouteresponsesWithRawResponse(client, server, auth)

    async def create_route_response(
        self,
        api_id: str,
        route_id: str,
        *,
        body: V2ApisRoutesRouteresponsesRequest | V2ApisRoutesRouteresponsesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRouteResponseResponse:
        """Creates a RouteResponse for a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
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
            await self._with_raw_response.create_route_response(
                api_id, route_id, body=body, request_options=request_options
            ),
        )

    async def delete_route_response(
        self,
        api_id: str,
        route_id: str,
        route_response_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_route_response(
                api_id, route_id, route_response_id, request_options=request_options
            ),
        )

    async def get_route_response(
        self,
        api_id: str,
        route_id: str,
        route_response_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRouteResponseResponse:
        """Gets a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_route_response(
                api_id, route_id, route_response_id, request_options=request_options
            ),
        )

    async def get_route_responses(
        self,
        api_id: str,
        route_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRouteResponsesResponse:
        """Gets the RouteResponses for a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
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
            await self._with_raw_response.get_route_responses(
                api_id, route_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_route_response(
        self,
        api_id: str,
        route_id: str,
        route_response_id: str,
        *,
        body: (
            V2ApisRoutesRouteresponsesRouteResponseIdRequest
            | V2ApisRoutesRouteresponsesRouteResponseIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRouteResponseResponse:
        """Updates a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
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
            await self._with_raw_response.update_route_response(
                api_id, route_id, route_response_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRouteresponsesWithRawResponse:
        return self._with_raw_response


class RouteresponsesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_route_response(
        self,
        api_id: str,
        route_id: str,
        *,
        body: V2ApisRoutesRouteresponsesRequest | V2ApisRoutesRouteresponsesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRouteResponseResponse, CreateRouteResponseErrorBody]:
        """Creates a RouteResponse for a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}/routeresponses"),
            path_params=[param[str]("ApiId", api_id), param[str]("RouteId", route_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRoutesRouteresponsesRequest | V2ApisRoutesRouteresponsesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRouteResponseResponse],
            error_mapper=create_route_response_error_mapper,
            request_options=request_options,
        )

    def delete_route_response(
        self, api_id: str, route_id: str, route_response_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRouteResponseErrorBody]:
        """Deletes a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}"),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("RouteId", route_id),
                param[str]("RouteResponseId", route_response_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_route_response_error_mapper,
            request_options=request_options,
        )

    def get_route_response(
        self, api_id: str, route_id: str, route_response_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRouteResponseResponse, GetRouteResponseErrorBody]:
        """Gets a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}"),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("RouteId", route_id),
                param[str]("RouteResponseId", route_response_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRouteResponseResponse],
            error_mapper=get_route_response_error_mapper,
            request_options=request_options,
        )

    def get_route_responses(
        self,
        api_id: str,
        route_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRouteResponsesResponse, GetRouteResponsesErrorBody]:
        """Gets the RouteResponses for a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}/routeresponses"),
            path_params=[param[str]("ApiId", api_id), param[str]("RouteId", route_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRouteResponsesResponse],
            error_mapper=get_route_responses_error_mapper,
            request_options=request_options,
        )

    def update_route_response(
        self,
        api_id: str,
        route_id: str,
        route_response_id: str,
        *,
        body: (
            V2ApisRoutesRouteresponsesRouteResponseIdRequest
            | V2ApisRoutesRouteresponsesRouteResponseIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRouteResponseResponse, UpdateRouteResponseErrorBody]:
        """Updates a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}"),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("RouteId", route_id),
                param[str]("RouteResponseId", route_response_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2ApisRoutesRouteresponsesRouteResponseIdRequest
                    | V2ApisRoutesRouteresponsesRouteResponseIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRouteResponseResponse],
            error_mapper=update_route_response_error_mapper,
            request_options=request_options,
        )


class AsyncRouteresponsesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_route_response(
        self,
        api_id: str,
        route_id: str,
        *,
        body: V2ApisRoutesRouteresponsesRequest | V2ApisRoutesRouteresponsesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRouteResponseResponse, CreateRouteResponseErrorBody]:
        """Creates a RouteResponse for a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}/routeresponses"),
            path_params=[param[str]("ApiId", api_id), param[str]("RouteId", route_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRoutesRouteresponsesRequest | V2ApisRoutesRouteresponsesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRouteResponseResponse],
            error_mapper=create_route_response_error_mapper,
            request_options=request_options,
        )

    async def delete_route_response(
        self,
        api_id: str,
        route_id: str,
        route_response_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteRouteResponseErrorBody]:
        """Deletes a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}"),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("RouteId", route_id),
                param[str]("RouteResponseId", route_response_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_route_response_error_mapper,
            request_options=request_options,
        )

    async def get_route_response(
        self,
        api_id: str,
        route_id: str,
        route_response_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRouteResponseResponse, GetRouteResponseErrorBody]:
        """Gets a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}"),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("RouteId", route_id),
                param[str]("RouteResponseId", route_response_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRouteResponseResponse],
            error_mapper=get_route_response_error_mapper,
            request_options=request_options,
        )

    async def get_route_responses(
        self,
        api_id: str,
        route_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRouteResponsesResponse, GetRouteResponsesErrorBody]:
        """Gets the RouteResponses for a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}/routeresponses"),
            path_params=[param[str]("ApiId", api_id), param[str]("RouteId", route_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRouteResponsesResponse],
            error_mapper=get_route_responses_error_mapper,
            request_options=request_options,
        )

    async def update_route_response(
        self,
        api_id: str,
        route_id: str,
        route_response_id: str,
        *,
        body: (
            V2ApisRoutesRouteresponsesRouteResponseIdRequest
            | V2ApisRoutesRouteresponsesRouteResponseIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRouteResponseResponse, UpdateRouteResponseErrorBody]:
        """Updates a RouteResponse.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            route_response_id: The route response ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}"),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("RouteId", route_id),
                param[str]("RouteResponseId", route_response_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2ApisRoutesRouteresponsesRouteResponseIdRequest
                    | V2ApisRoutesRouteresponsesRouteResponseIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRouteResponseResponse],
            error_mapper=update_route_response_error_mapper,
            request_options=request_options,
        )
