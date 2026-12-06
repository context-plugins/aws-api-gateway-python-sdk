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
from ..errors.create_product_page_error import CreateProductPageErrorBody, create_product_page_error_mapper
from ..errors.delete_product_page_error import DeleteProductPageErrorBody, delete_product_page_error_mapper
from ..errors.get_product_page_error import GetProductPageErrorBody, get_product_page_error_mapper
from ..errors.list_product_pages_error import ListProductPagesErrorBody, list_product_pages_error_mapper
from ..errors.update_product_page_error import UpdateProductPageErrorBody, update_product_page_error_mapper
from ..models.create_product_page_response import CreateProductPageResponse
from ..models.get_product_page_response import GetProductPageResponse
from ..models.list_product_pages_response import ListProductPagesResponse
from ..models.update_product_page_response import UpdateProductPageResponse
from ..models.v2_portalproducts_productpages_request import (
    V2PortalproductsProductpagesRequest,
    V2PortalproductsProductpagesRequestDict,
)
from ..models.v2_portalproducts_productpages_request_update_product_page import (
    V2PortalproductsProductpagesRequestUpdateProductPage,
    V2PortalproductsProductpagesRequestUpdateProductPageDict,
)
from ..server.server import Server


class Productpages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProductpagesWithRawResponse(client, server, auth)

    def create_product_page(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsProductpagesRequest | V2PortalproductsProductpagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProductPageResponse:
        """Creates a new product page for a portal product.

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
            self._with_raw_response.create_product_page(portal_product_id, body=body, request_options=request_options)
        )

    def delete_product_page(
        self, portal_product_id: str, product_page_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_product_page(
                portal_product_id, product_page_id, request_options=request_options
            ),
        )

    def get_product_page(
        self,
        portal_product_id: str,
        product_page_id: str,
        *,
        resource_owner_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetProductPageResponse:
        """Gets a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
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
            self._with_raw_response.get_product_page(
                portal_product_id,
                product_page_id,
                resource_owner_account_id=resource_owner_account_id,
                request_options=request_options,
            ),
        )

    def list_product_pages(
        self,
        portal_product_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProductPagesResponse:
        """Lists the product pages for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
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
            self._with_raw_response.list_product_pages(
                portal_product_id,
                max_results=max_results,
                next_token=next_token,
                resource_owner_account_id=resource_owner_account_id,
                request_options=request_options,
            ),
        )

    def update_product_page(
        self,
        portal_product_id: str,
        product_page_id: str,
        *,
        body: (
            V2PortalproductsProductpagesRequestUpdateProductPage
            | V2PortalproductsProductpagesRequestUpdateProductPageDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProductPageResponse:
        """Updates a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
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
            self._with_raw_response.update_product_page(
                portal_product_id, product_page_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ProductpagesWithRawResponse:
        return self._with_raw_response


class AsyncProductpages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProductpagesWithRawResponse(client, server, auth)

    async def create_product_page(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsProductpagesRequest | V2PortalproductsProductpagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProductPageResponse:
        """Creates a new product page for a portal product.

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
            await self._with_raw_response.create_product_page(
                portal_product_id, body=body, request_options=request_options
            ),
        )

    async def delete_product_page(
        self, portal_product_id: str, product_page_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_product_page(
                portal_product_id, product_page_id, request_options=request_options
            ),
        )

    async def get_product_page(
        self,
        portal_product_id: str,
        product_page_id: str,
        *,
        resource_owner_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetProductPageResponse:
        """Gets a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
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
            await self._with_raw_response.get_product_page(
                portal_product_id,
                product_page_id,
                resource_owner_account_id=resource_owner_account_id,
                request_options=request_options,
            ),
        )

    async def list_product_pages(
        self,
        portal_product_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProductPagesResponse:
        """Lists the product pages for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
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
            await self._with_raw_response.list_product_pages(
                portal_product_id,
                max_results=max_results,
                next_token=next_token,
                resource_owner_account_id=resource_owner_account_id,
                request_options=request_options,
            ),
        )

    async def update_product_page(
        self,
        portal_product_id: str,
        product_page_id: str,
        *,
        body: (
            V2PortalproductsProductpagesRequestUpdateProductPage
            | V2PortalproductsProductpagesRequestUpdateProductPageDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProductPageResponse:
        """Updates a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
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
            await self._with_raw_response.update_product_page(
                portal_product_id, product_page_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncProductpagesWithRawResponse:
        return self._with_raw_response


class ProductpagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_product_page(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsProductpagesRequest | V2PortalproductsProductpagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProductPageResponse, CreateProductPageErrorBody]:
        """Creates a new product page for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productpages"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalproductsProductpagesRequest | V2PortalproductsProductpagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProductPageResponse],
            error_mapper=create_product_page_error_mapper,
            request_options=request_options,
        )

    def delete_product_page(
        self, portal_product_id: str, product_page_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteProductPageErrorBody]:
        """Deletes a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}"),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductPageId", product_page_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_product_page_error_mapper,
            request_options=request_options,
        )

    def get_product_page(
        self,
        portal_product_id: str,
        product_page_id: str,
        *,
        resource_owner_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProductPageResponse, GetProductPageErrorBody]:
        """Gets a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
            resource_owner_account_id: The account ID of the resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}"),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductPageId", product_page_id),
            ],
            query_params=[param[str | None]("resourceOwnerAccountId", resource_owner_account_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProductPageResponse],
            error_mapper=get_product_page_error_mapper,
            request_options=request_options,
        )

    def list_product_pages(
        self,
        portal_product_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProductPagesResponse, ListProductPagesErrorBody]:
        """Lists the product pages for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            resource_owner_account_id: The account ID of the resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productpages"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            query_params=[
                param[str | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("resourceOwnerAccountId", resource_owner_account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProductPagesResponse],
            error_mapper=list_product_pages_error_mapper,
            request_options=request_options,
        )

    def update_product_page(
        self,
        portal_product_id: str,
        product_page_id: str,
        *,
        body: (
            V2PortalproductsProductpagesRequestUpdateProductPage
            | V2PortalproductsProductpagesRequestUpdateProductPageDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProductPageResponse, UpdateProductPageErrorBody]:
        """Updates a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}"),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductPageId", product_page_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2PortalproductsProductpagesRequestUpdateProductPage
                    | V2PortalproductsProductpagesRequestUpdateProductPageDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProductPageResponse],
            error_mapper=update_product_page_error_mapper,
            request_options=request_options,
        )


class AsyncProductpagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_product_page(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsProductpagesRequest | V2PortalproductsProductpagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProductPageResponse, CreateProductPageErrorBody]:
        """Creates a new product page for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productpages"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalproductsProductpagesRequest | V2PortalproductsProductpagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProductPageResponse],
            error_mapper=create_product_page_error_mapper,
            request_options=request_options,
        )

    async def delete_product_page(
        self, portal_product_id: str, product_page_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteProductPageErrorBody]:
        """Deletes a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}"),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductPageId", product_page_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_product_page_error_mapper,
            request_options=request_options,
        )

    async def get_product_page(
        self,
        portal_product_id: str,
        product_page_id: str,
        *,
        resource_owner_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProductPageResponse, GetProductPageErrorBody]:
        """Gets a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
            resource_owner_account_id: The account ID of the resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}"),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductPageId", product_page_id),
            ],
            query_params=[param[str | None]("resourceOwnerAccountId", resource_owner_account_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProductPageResponse],
            error_mapper=get_product_page_error_mapper,
            request_options=request_options,
        )

    async def list_product_pages(
        self,
        portal_product_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProductPagesResponse, ListProductPagesErrorBody]:
        """Lists the product pages for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            resource_owner_account_id: The account ID of the resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productpages"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            query_params=[
                param[str | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("resourceOwnerAccountId", resource_owner_account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProductPagesResponse],
            error_mapper=list_product_pages_error_mapper,
            request_options=request_options,
        )

    async def update_product_page(
        self,
        portal_product_id: str,
        product_page_id: str,
        *,
        body: (
            V2PortalproductsProductpagesRequestUpdateProductPage
            | V2PortalproductsProductpagesRequestUpdateProductPageDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProductPageResponse, UpdateProductPageErrorBody]:
        """Updates a product page of a portal product.

        Args:
            portal_product_id: The portal product identifier.
            product_page_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}"),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductPageId", product_page_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2PortalproductsProductpagesRequestUpdateProductPage
                    | V2PortalproductsProductpagesRequestUpdateProductPageDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProductPageResponse],
            error_mapper=update_product_page_error_mapper,
            request_options=request_options,
        )
