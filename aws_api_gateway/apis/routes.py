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
from ..errors.create_route_error import CreateRouteErrorBody, create_route_error_mapper
from ..errors.delete_route_error import DeleteRouteErrorBody, delete_route_error_mapper
from ..errors.get_route_error import GetRouteErrorBody, get_route_error_mapper
from ..errors.get_routes_error import GetRoutesErrorBody, get_routes_error_mapper
from ..errors.update_route_error import UpdateRouteErrorBody, update_route_error_mapper
from ..models.create_route_result import CreateRouteResult
from ..models.get_route_result import GetRouteResult
from ..models.get_routes_response import GetRoutesResponse
from ..models.update_route_result import UpdateRouteResult
from ..models.v2_apis_routes_request import V2ApisRoutesRequest, V2ApisRoutesRequestDict
from ..models.v2_apis_routes_request_update_route import (
    V2ApisRoutesRequestUpdateRoute,
    V2ApisRoutesRequestUpdateRouteDict,
)
from ..server.server import Server


class Routes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RoutesWithRawResponse(client, server, auth)

    def create_route(
        self,
        api_id: str,
        *,
        body: V2ApisRoutesRequest | V2ApisRoutesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRouteResult:
        """Creates a Route for an API.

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
        return unwrap(self._with_raw_response.create_route(api_id, body=body, request_options=request_options))

    def delete_route(self, api_id: str, route_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_route(api_id, route_id, request_options=request_options))

    def get_route(
        self, api_id: str, route_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRouteResult:
        """Gets a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.get_route(api_id, route_id, request_options=request_options))

    def get_routes(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRoutesResponse:
        """Gets the Routes for an API.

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
            self._with_raw_response.get_routes(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_route(
        self,
        api_id: str,
        route_id: str,
        *,
        body: V2ApisRoutesRequestUpdateRoute | V2ApisRoutesRequestUpdateRouteDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRouteResult:
        """Updates a Route.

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
            self._with_raw_response.update_route(api_id, route_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RoutesWithRawResponse:
        return self._with_raw_response


class AsyncRoutes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRoutesWithRawResponse(client, server, auth)

    async def create_route(
        self,
        api_id: str,
        *,
        body: V2ApisRoutesRequest | V2ApisRoutesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRouteResult:
        """Creates a Route for an API.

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
        return unwrap(await self._with_raw_response.create_route(api_id, body=body, request_options=request_options))

    async def delete_route(
        self, api_id: str, route_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.delete_route(api_id, route_id, request_options=request_options))

    async def get_route(
        self, api_id: str, route_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRouteResult:
        """Gets a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.get_route(api_id, route_id, request_options=request_options))

    async def get_routes(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRoutesResponse:
        """Gets the Routes for an API.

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
            await self._with_raw_response.get_routes(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_route(
        self,
        api_id: str,
        route_id: str,
        *,
        body: V2ApisRoutesRequestUpdateRoute | V2ApisRoutesRequestUpdateRouteDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRouteResult:
        """Updates a Route.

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
            await self._with_raw_response.update_route(api_id, route_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRoutesWithRawResponse:
        return self._with_raw_response


class RoutesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_route(
        self,
        api_id: str,
        *,
        body: V2ApisRoutesRequest | V2ApisRoutesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRouteResult, CreateRouteErrorBody]:
        """Creates a Route for an API.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/routes"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRoutesRequest | V2ApisRoutesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRouteResult],
            error_mapper=create_route_error_mapper,
            request_options=request_options,
        )

    def delete_route(
        self, api_id: str, route_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRouteErrorBody]:
        """Deletes a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("RouteId", route_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_route_error_mapper,
            request_options=request_options,
        )

    def get_route(
        self, api_id: str, route_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRouteResult, GetRouteErrorBody]:
        """Gets a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("RouteId", route_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRouteResult],
            error_mapper=get_route_error_mapper,
            request_options=request_options,
        )

    def get_routes(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRoutesResponse, GetRoutesErrorBody]:
        """Gets the Routes for an API.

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
            url_template=self._server.default("/v2/apis/{ApiId}/routes"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRoutesResponse],
            error_mapper=get_routes_error_mapper,
            request_options=request_options,
        )

    def update_route(
        self,
        api_id: str,
        route_id: str,
        *,
        body: V2ApisRoutesRequestUpdateRoute | V2ApisRoutesRequestUpdateRouteDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRouteResult, UpdateRouteErrorBody]:
        """Updates a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("RouteId", route_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRoutesRequestUpdateRoute | V2ApisRoutesRequestUpdateRouteDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRouteResult],
            error_mapper=update_route_error_mapper,
            request_options=request_options,
        )


class AsyncRoutesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_route(
        self,
        api_id: str,
        *,
        body: V2ApisRoutesRequest | V2ApisRoutesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRouteResult, CreateRouteErrorBody]:
        """Creates a Route for an API.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/routes"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRoutesRequest | V2ApisRoutesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRouteResult],
            error_mapper=create_route_error_mapper,
            request_options=request_options,
        )

    async def delete_route(
        self, api_id: str, route_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRouteErrorBody]:
        """Deletes a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("RouteId", route_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_route_error_mapper,
            request_options=request_options,
        )

    async def get_route(
        self, api_id: str, route_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRouteResult, GetRouteErrorBody]:
        """Gets a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("RouteId", route_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRouteResult],
            error_mapper=get_route_error_mapper,
            request_options=request_options,
        )

    async def get_routes(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRoutesResponse, GetRoutesErrorBody]:
        """Gets the Routes for an API.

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
            url_template=self._server.default("/v2/apis/{ApiId}/routes"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRoutesResponse],
            error_mapper=get_routes_error_mapper,
            request_options=request_options,
        )

    async def update_route(
        self,
        api_id: str,
        route_id: str,
        *,
        body: V2ApisRoutesRequestUpdateRoute | V2ApisRoutesRequestUpdateRouteDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRouteResult, UpdateRouteErrorBody]:
        """Updates a Route.

        Args:
            api_id: The API identifier.
            route_id: The route ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/routes/{RouteId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("RouteId", route_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRoutesRequestUpdateRoute | V2ApisRoutesRequestUpdateRouteDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRouteResult],
            error_mapper=update_route_error_mapper,
            request_options=request_options,
        )
