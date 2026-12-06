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
from ..errors.delete_connection_error import DeleteConnectionErrorBody, delete_connection_error_mapper
from ..errors.get_connection_error import GetConnectionErrorBody, get_connection_error_mapper
from ..errors.post_to_connection_error import PostToConnectionErrorBody, post_to_connection_error_mapper
from ..models.get_connection_response import GetConnectionResponse
from ..server.server import Server


class Connections:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectionsWithRawResponse(client, server, auth)

    def delete_connection(self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Delete the connection with the provided id.

        Args:
            connection_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException GoneException LimitExceededException ``error`` is ``dict[str, Any] |
                RawError``."""
        return unwrap(self._with_raw_response.delete_connection(connection_id, request_options=request_options))

    def get_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetConnectionResponse:
        """Get information about the connection with the provided id.

        Args:
            connection_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException GoneException LimitExceededException ``error`` is ``dict[str, Any] |
                RawError``."""
        return unwrap(self._with_raw_response.get_connection(connection_id, request_options=request_options))

    def post_to_connection(
        self, connection_id: str, *, body: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Sends the provided data to the specified connection.

        Args:
            connection_id: The identifier of the connection that a specific client is using.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException GoneException LimitExceededException PayloadTooLargeException ``error`` is
                ``dict[str, Any] | PayloadTooLargeException | RawError``."""
        return unwrap(
            self._with_raw_response.post_to_connection(connection_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ConnectionsWithRawResponse:
        return self._with_raw_response


class AsyncConnections:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectionsWithRawResponse(client, server, auth)

    async def delete_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Delete the connection with the provided id.

        Args:
            connection_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException GoneException LimitExceededException ``error`` is ``dict[str, Any] |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_connection(connection_id, request_options=request_options))

    async def get_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetConnectionResponse:
        """Get information about the connection with the provided id.

        Args:
            connection_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException GoneException LimitExceededException ``error`` is ``dict[str, Any] |
                RawError``."""
        return unwrap(await self._with_raw_response.get_connection(connection_id, request_options=request_options))

    async def post_to_connection(
        self, connection_id: str, *, body: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Sends the provided data to the specified connection.

        Args:
            connection_id: The identifier of the connection that a specific client is using.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException GoneException LimitExceededException PayloadTooLargeException ``error`` is
                ``dict[str, Any] | PayloadTooLargeException | RawError``."""
        return unwrap(
            await self._with_raw_response.post_to_connection(connection_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncConnectionsWithRawResponse:
        return self._with_raw_response


class ConnectionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteConnectionErrorBody]:
        """Delete the connection with the provided id.

        Args:
            connection_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_api_gateway_connections_api("/@connections/{ConnectionId}"),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    def get_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectionResponse, GetConnectionErrorBody]:
        """Get information about the connection with the provided id.

        Args:
            connection_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_api_gateway_connections_api("/@connections/{ConnectionId}"),
            path_params=[param[str]("ConnectionId", connection_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectionResponse],
            error_mapper=get_connection_error_mapper,
            request_options=request_options,
        )

    def post_to_connection(
        self, connection_id: str, *, body: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, PostToConnectionErrorBody]:
        """Sends the provided data to the specified connection.

        Args:
            connection_id: The identifier of the connection that a specific client is using.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_api_gateway_connections_api("/@connections/{ConnectionId}"),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=post_to_connection_error_mapper,
            request_options=request_options,
        )


class AsyncConnectionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteConnectionErrorBody]:
        """Delete the connection with the provided id.

        Args:
            connection_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_api_gateway_connections_api("/@connections/{ConnectionId}"),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    async def get_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectionResponse, GetConnectionErrorBody]:
        """Get information about the connection with the provided id.

        Args:
            connection_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_api_gateway_connections_api("/@connections/{ConnectionId}"),
            path_params=[param[str]("ConnectionId", connection_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectionResponse],
            error_mapper=get_connection_error_mapper,
            request_options=request_options,
        )

    async def post_to_connection(
        self, connection_id: str, *, body: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, PostToConnectionErrorBody]:
        """Sends the provided data to the specified connection.

        Args:
            connection_id: The identifier of the connection that a specific client is using.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_api_gateway_connections_api("/@connections/{ConnectionId}"),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=post_to_connection_error_mapper,
            request_options=request_options,
        )
