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
from ..errors.create_portal_error import CreatePortalErrorBody, create_portal_error_mapper
from ..errors.delete_portal_error import DeletePortalErrorBody, delete_portal_error_mapper
from ..errors.get_portal_error import GetPortalErrorBody, get_portal_error_mapper
from ..errors.list_portals_error import ListPortalsErrorBody, list_portals_error_mapper
from ..errors.update_portal_error import UpdatePortalErrorBody, update_portal_error_mapper
from ..models.create_portal_response import CreatePortalResponse
from ..models.get_portal_response import GetPortalResponse
from ..models.list_portals_response import ListPortalsResponse
from ..models.update_portal_response import UpdatePortalResponse
from ..models.v2_portals_request import V2PortalsRequest, V2PortalsRequestDict
from ..models.v2_portals_request_update_portal import V2PortalsRequestUpdatePortal, V2PortalsRequestUpdatePortalDict
from ..server.server import Server


class Portals:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PortalsWithRawResponse(client, server, auth)

    def create_portal(
        self,
        *,
        body: V2PortalsRequest | V2PortalsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePortalResponse:
        """Creates a portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.create_portal(body=body, request_options=request_options))

    def delete_portal(self, portal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_portal(portal_id, request_options=request_options))

    def get_portal(self, portal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetPortalResponse:
        """Gets a portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.get_portal(portal_id, request_options=request_options))

    def list_portals(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPortalsResponse:
        """Lists portals.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_portals(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_portal(
        self,
        portal_id: str,
        *,
        body: V2PortalsRequestUpdatePortal | V2PortalsRequestUpdatePortalDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePortalResponse:
        """Updates a portal.

        Args:
            portal_id: The portal identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException NotFoundException
                TooManyRequestsException ``error`` is ``ApigatewayBadRequestException | AccessDeniedException |
                ApigatewayNotFoundException | ApigatewayConflictException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.update_portal(portal_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PortalsWithRawResponse:
        return self._with_raw_response


class AsyncPortals:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPortalsWithRawResponse(client, server, auth)

    async def create_portal(
        self,
        *,
        body: V2PortalsRequest | V2PortalsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePortalResponse:
        """Creates a portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_portal(body=body, request_options=request_options))

    async def delete_portal(self, portal_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes a portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_portal(portal_id, request_options=request_options))

    async def get_portal(
        self, portal_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPortalResponse:
        """Gets a portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.get_portal(portal_id, request_options=request_options))

    async def list_portals(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPortalsResponse:
        """Lists portals.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_portals(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_portal(
        self,
        portal_id: str,
        *,
        body: V2PortalsRequestUpdatePortal | V2PortalsRequestUpdatePortalDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePortalResponse:
        """Updates a portal.

        Args:
            portal_id: The portal identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException NotFoundException
                TooManyRequestsException ``error`` is ``ApigatewayBadRequestException | AccessDeniedException |
                ApigatewayNotFoundException | ApigatewayConflictException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_portal(portal_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPortalsWithRawResponse:
        return self._with_raw_response


class PortalsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_portal(
        self,
        *,
        body: V2PortalsRequest | V2PortalsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePortalResponse, CreatePortalErrorBody]:
        """Creates a portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portals"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalsRequest | V2PortalsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePortalResponse],
            error_mapper=create_portal_error_mapper,
            request_options=request_options,
        )

    def delete_portal(
        self, portal_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePortalErrorBody]:
        """Deletes a portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/portals/{PortalId}"),
            path_params=[param[str]("PortalId", portal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_portal_error_mapper,
            request_options=request_options,
        )

    def get_portal(
        self, portal_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPortalResponse, GetPortalErrorBody]:
        """Gets a portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portals/{PortalId}"),
            path_params=[param[str]("PortalId", portal_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPortalResponse],
            error_mapper=get_portal_error_mapper,
            request_options=request_options,
        )

    def list_portals(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPortalsResponse, ListPortalsErrorBody]:
        """Lists portals.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portals"),
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPortalsResponse],
            error_mapper=list_portals_error_mapper,
            request_options=request_options,
        )

    def update_portal(
        self,
        portal_id: str,
        *,
        body: V2PortalsRequestUpdatePortal | V2PortalsRequestUpdatePortalDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePortalResponse, UpdatePortalErrorBody]:
        """Updates a portal.

        Args:
            portal_id: The portal identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/portals/{PortalId}"),
            path_params=[param[str]("PortalId", portal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalsRequestUpdatePortal | V2PortalsRequestUpdatePortalDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePortalResponse],
            error_mapper=update_portal_error_mapper,
            request_options=request_options,
        )


class AsyncPortalsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_portal(
        self,
        *,
        body: V2PortalsRequest | V2PortalsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePortalResponse, CreatePortalErrorBody]:
        """Creates a portal.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portals"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalsRequest | V2PortalsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePortalResponse],
            error_mapper=create_portal_error_mapper,
            request_options=request_options,
        )

    async def delete_portal(
        self, portal_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePortalErrorBody]:
        """Deletes a portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/portals/{PortalId}"),
            path_params=[param[str]("PortalId", portal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_portal_error_mapper,
            request_options=request_options,
        )

    async def get_portal(
        self, portal_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPortalResponse, GetPortalErrorBody]:
        """Gets a portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portals/{PortalId}"),
            path_params=[param[str]("PortalId", portal_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPortalResponse],
            error_mapper=get_portal_error_mapper,
            request_options=request_options,
        )

    async def list_portals(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPortalsResponse, ListPortalsErrorBody]:
        """Lists portals.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portals"),
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPortalsResponse],
            error_mapper=list_portals_error_mapper,
            request_options=request_options,
        )

    async def update_portal(
        self,
        portal_id: str,
        *,
        body: V2PortalsRequestUpdatePortal | V2PortalsRequestUpdatePortalDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePortalResponse, UpdatePortalErrorBody]:
        """Updates a portal.

        Args:
            portal_id: The portal identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/portals/{PortalId}"),
            path_params=[param[str]("PortalId", portal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalsRequestUpdatePortal | V2PortalsRequestUpdatePortalDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePortalResponse],
            error_mapper=update_portal_error_mapper,
            request_options=request_options,
        )
