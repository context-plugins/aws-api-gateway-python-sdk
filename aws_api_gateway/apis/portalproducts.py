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
from ..errors.create_portal_product_error import CreatePortalProductErrorBody, create_portal_product_error_mapper
from ..errors.delete_portal_product_error import DeletePortalProductErrorBody, delete_portal_product_error_mapper
from ..errors.get_portal_product_error import GetPortalProductErrorBody, get_portal_product_error_mapper
from ..errors.list_portal_products_error import ListPortalProductsErrorBody, list_portal_products_error_mapper
from ..errors.update_portal_product_error import UpdatePortalProductErrorBody, update_portal_product_error_mapper
from ..models.create_portal_product_response import CreatePortalProductResponse
from ..models.get_portal_product_response import GetPortalProductResponse
from ..models.list_portal_products_response import ListPortalProductsResponse
from ..models.update_portal_product_response import UpdatePortalProductResponse
from ..models.v2_portalproducts_request import V2PortalproductsRequest, V2PortalproductsRequestDict
from ..models.v2_portalproducts_request_update_portal_product import (
    V2PortalproductsRequestUpdatePortalProduct,
    V2PortalproductsRequestUpdatePortalProductDict,
)
from ..server.server import Server


class Portalproducts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PortalproductsWithRawResponse(client, server, auth)

    def create_portal_product(
        self,
        *,
        body: V2PortalproductsRequest | V2PortalproductsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePortalProductResponse:
        """Creates a new portal product.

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
        return unwrap(self._with_raw_response.create_portal_product(body=body, request_options=request_options))

    def delete_portal_product(
        self, portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a portal product.

        Args:
            portal_product_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_portal_product(portal_product_id, request_options=request_options))

    def get_portal_product(
        self,
        portal_product_id: str,
        *,
        resource_owner_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPortalProductResponse:
        """Gets a portal product.

        Args:
            portal_product_id: The portal product identifier.
            resource_owner_account_id: The account ID of the resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_portal_product(
                portal_product_id, resource_owner_account_id=resource_owner_account_id, request_options=request_options
            ),
        )

    def list_portal_products(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPortalProductsResponse:
        """Lists portal products.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            resource_owner: The resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_portal_products(
                max_results=max_results,
                next_token=next_token,
                resource_owner=resource_owner,
                request_options=request_options,
            ),
        )

    def update_portal_product(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsRequestUpdatePortalProduct | V2PortalproductsRequestUpdatePortalProductDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePortalProductResponse:
        """Updates the portal product.

        Args:
            portal_product_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.update_portal_product(portal_product_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PortalproductsWithRawResponse:
        return self._with_raw_response


class AsyncPortalproducts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPortalproductsWithRawResponse(client, server, auth)

    async def create_portal_product(
        self,
        *,
        body: V2PortalproductsRequest | V2PortalproductsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePortalProductResponse:
        """Creates a new portal product.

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
        return unwrap(await self._with_raw_response.create_portal_product(body=body, request_options=request_options))

    async def delete_portal_product(
        self, portal_product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a portal product.

        Args:
            portal_product_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_portal_product(portal_product_id, request_options=request_options)
        )

    async def get_portal_product(
        self,
        portal_product_id: str,
        *,
        resource_owner_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPortalProductResponse:
        """Gets a portal product.

        Args:
            portal_product_id: The portal product identifier.
            resource_owner_account_id: The account ID of the resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_portal_product(
                portal_product_id, resource_owner_account_id=resource_owner_account_id, request_options=request_options
            ),
        )

    async def list_portal_products(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPortalProductsResponse:
        """Lists portal products.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            resource_owner: The resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_portal_products(
                max_results=max_results,
                next_token=next_token,
                resource_owner=resource_owner,
                request_options=request_options,
            ),
        )

    async def update_portal_product(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsRequestUpdatePortalProduct | V2PortalproductsRequestUpdatePortalProductDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePortalProductResponse:
        """Updates the portal product.

        Args:
            portal_product_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_portal_product(
                portal_product_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPortalproductsWithRawResponse:
        return self._with_raw_response


class PortalproductsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_portal_product(
        self,
        *,
        body: V2PortalproductsRequest | V2PortalproductsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePortalProductResponse, CreatePortalProductErrorBody]:
        """Creates a new portal product.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portalproducts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalproductsRequest | V2PortalproductsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePortalProductResponse],
            error_mapper=create_portal_product_error_mapper,
            request_options=request_options,
        )

    def delete_portal_product(
        self, portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePortalProductErrorBody]:
        """Deletes a portal product.

        Args:
            portal_product_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_portal_product_error_mapper,
            request_options=request_options,
        )

    def get_portal_product(
        self,
        portal_product_id: str,
        *,
        resource_owner_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPortalProductResponse, GetPortalProductErrorBody]:
        """Gets a portal product.

        Args:
            portal_product_id: The portal product identifier.
            resource_owner_account_id: The account ID of the resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            query_params=[param[str | None]("resourceOwnerAccountId", resource_owner_account_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPortalProductResponse],
            error_mapper=get_portal_product_error_mapper,
            request_options=request_options,
        )

    def list_portal_products(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPortalProductsResponse, ListPortalProductsErrorBody]:
        """Lists portal products.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            resource_owner: The resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portalproducts"),
            query_params=[
                param[str | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("resourceOwner", resource_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPortalProductsResponse],
            error_mapper=list_portal_products_error_mapper,
            request_options=request_options,
        )

    def update_portal_product(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsRequestUpdatePortalProduct | V2PortalproductsRequestUpdatePortalProductDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePortalProductResponse, UpdatePortalProductErrorBody]:
        """Updates the portal product.

        Args:
            portal_product_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2PortalproductsRequestUpdatePortalProduct | V2PortalproductsRequestUpdatePortalProductDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePortalProductResponse],
            error_mapper=update_portal_product_error_mapper,
            request_options=request_options,
        )


class AsyncPortalproductsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_portal_product(
        self,
        *,
        body: V2PortalproductsRequest | V2PortalproductsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePortalProductResponse, CreatePortalProductErrorBody]:
        """Creates a new portal product.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portalproducts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalproductsRequest | V2PortalproductsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePortalProductResponse],
            error_mapper=create_portal_product_error_mapper,
            request_options=request_options,
        )

    async def delete_portal_product(
        self, portal_product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePortalProductErrorBody]:
        """Deletes a portal product.

        Args:
            portal_product_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_portal_product_error_mapper,
            request_options=request_options,
        )

    async def get_portal_product(
        self,
        portal_product_id: str,
        *,
        resource_owner_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPortalProductResponse, GetPortalProductErrorBody]:
        """Gets a portal product.

        Args:
            portal_product_id: The portal product identifier.
            resource_owner_account_id: The account ID of the resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            query_params=[param[str | None]("resourceOwnerAccountId", resource_owner_account_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPortalProductResponse],
            error_mapper=get_portal_product_error_mapper,
            request_options=request_options,
        )

    async def list_portal_products(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPortalProductsResponse, ListPortalProductsErrorBody]:
        """Lists portal products.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            resource_owner: The resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portalproducts"),
            query_params=[
                param[str | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("resourceOwner", resource_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPortalProductsResponse],
            error_mapper=list_portal_products_error_mapper,
            request_options=request_options,
        )

    async def update_portal_product(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsRequestUpdatePortalProduct | V2PortalproductsRequestUpdatePortalProductDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePortalProductResponse, UpdatePortalProductErrorBody]:
        """Updates the portal product.

        Args:
            portal_product_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2PortalproductsRequestUpdatePortalProduct | V2PortalproductsRequestUpdatePortalProductDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePortalProductResponse],
            error_mapper=update_portal_product_error_mapper,
            request_options=request_options,
        )
