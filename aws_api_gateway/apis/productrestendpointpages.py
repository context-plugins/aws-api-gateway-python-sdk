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
from ..errors.create_product_rest_endpoint_page_error import (
    CreateProductRestEndpointPageErrorBody,
    create_product_rest_endpoint_page_error_mapper,
)
from ..errors.delete_product_rest_endpoint_page_error import (
    DeleteProductRestEndpointPageErrorBody,
    delete_product_rest_endpoint_page_error_mapper,
)
from ..errors.get_product_rest_endpoint_page_error import (
    GetProductRestEndpointPageErrorBody,
    get_product_rest_endpoint_page_error_mapper,
)
from ..errors.list_product_rest_endpoint_pages_error import (
    ListProductRestEndpointPagesErrorBody,
    list_product_rest_endpoint_pages_error_mapper,
)
from ..errors.update_product_rest_endpoint_page_error import (
    UpdateProductRestEndpointPageErrorBody,
    update_product_rest_endpoint_page_error_mapper,
)
from ..models.create_product_rest_endpoint_page_response import CreateProductRestEndpointPageResponse
from ..models.get_product_rest_endpoint_page_response import GetProductRestEndpointPageResponse
from ..models.list_product_rest_endpoint_pages_response import ListProductRestEndpointPagesResponse
from ..models.update_product_rest_endpoint_page_response import UpdateProductRestEndpointPageResponse
from ..models.v2_portalproducts_productrestendpointpages_request import (
    V2PortalproductsProductrestendpointpagesRequest,
    V2PortalproductsProductrestendpointpagesRequestDict,
)
from ..models.v2_portalproducts_productrestendpointpages_request_update_product_rest_endpoint_page import (
    V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage,
    V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict,
)
from ..server.server import Server


class Productrestendpointpages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProductrestendpointpagesWithRawResponse(client, server, auth)

    def create_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        *,
        body: (
            V2PortalproductsProductrestendpointpagesRequest | V2PortalproductsProductrestendpointpagesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProductRestEndpointPageResponse:
        """Creates a product REST endpoint page for a portal product.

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
            self._with_raw_response.create_product_rest_endpoint_page(
                portal_product_id, body=body, request_options=request_options
            ),
        )

    def delete_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_product_rest_endpoint_page(
                portal_product_id, product_rest_endpoint_page_id, request_options=request_options
            ),
        )

    def get_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        include_raw_display_content: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetProductRestEndpointPageResponse:
        """Gets a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
            include_raw_display_content: The query parameter to include raw display content.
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
            self._with_raw_response.get_product_rest_endpoint_page(
                portal_product_id,
                product_rest_endpoint_page_id,
                include_raw_display_content=include_raw_display_content,
                resource_owner_account_id=resource_owner_account_id,
                request_options=request_options,
            ),
        )

    def list_product_rest_endpoint_pages(
        self,
        portal_product_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProductRestEndpointPagesResponse:
        """Lists the product REST endpoint pages of a portal product.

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
            self._with_raw_response.list_product_rest_endpoint_pages(
                portal_product_id,
                max_results=max_results,
                next_token=next_token,
                resource_owner_account_id=resource_owner_account_id,
                request_options=request_options,
            ),
        )

    def update_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        body: (
            V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage
            | V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProductRestEndpointPageResponse:
        """Updates a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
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
            self._with_raw_response.update_product_rest_endpoint_page(
                portal_product_id, product_rest_endpoint_page_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ProductrestendpointpagesWithRawResponse:
        return self._with_raw_response


class AsyncProductrestendpointpages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProductrestendpointpagesWithRawResponse(client, server, auth)

    async def create_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        *,
        body: (
            V2PortalproductsProductrestendpointpagesRequest | V2PortalproductsProductrestendpointpagesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProductRestEndpointPageResponse:
        """Creates a product REST endpoint page for a portal product.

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
            await self._with_raw_response.create_product_rest_endpoint_page(
                portal_product_id, body=body, request_options=request_options
            ),
        )

    async def delete_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | AccessDeniedException | ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_product_rest_endpoint_page(
                portal_product_id, product_rest_endpoint_page_id, request_options=request_options
            ),
        )

    async def get_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        include_raw_display_content: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetProductRestEndpointPageResponse:
        """Gets a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
            include_raw_display_content: The query parameter to include raw display content.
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
            await self._with_raw_response.get_product_rest_endpoint_page(
                portal_product_id,
                product_rest_endpoint_page_id,
                include_raw_display_content=include_raw_display_content,
                resource_owner_account_id=resource_owner_account_id,
                request_options=request_options,
            ),
        )

    async def list_product_rest_endpoint_pages(
        self,
        portal_product_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProductRestEndpointPagesResponse:
        """Lists the product REST endpoint pages of a portal product.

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
            await self._with_raw_response.list_product_rest_endpoint_pages(
                portal_product_id,
                max_results=max_results,
                next_token=next_token,
                resource_owner_account_id=resource_owner_account_id,
                request_options=request_options,
            ),
        )

    async def update_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        body: (
            V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage
            | V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProductRestEndpointPageResponse:
        """Updates a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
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
            await self._with_raw_response.update_product_rest_endpoint_page(
                portal_product_id, product_rest_endpoint_page_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncProductrestendpointpagesWithRawResponse:
        return self._with_raw_response


class ProductrestendpointpagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        *,
        body: (
            V2PortalproductsProductrestendpointpagesRequest | V2PortalproductsProductrestendpointpagesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProductRestEndpointPageResponse, CreateProductRestEndpointPageErrorBody]:
        """Creates a product REST endpoint page for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productrestendpointpages"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2PortalproductsProductrestendpointpagesRequest
                    | V2PortalproductsProductrestendpointpagesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProductRestEndpointPageResponse],
            error_mapper=create_product_rest_endpoint_page_error_mapper,
            request_options=request_options,
        )

    def delete_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteProductRestEndpointPageErrorBody]:
        """Deletes a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}"
            ),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductRestEndpointPageId", product_rest_endpoint_page_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_product_rest_endpoint_page_error_mapper,
            request_options=request_options,
        )

    def get_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        include_raw_display_content: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProductRestEndpointPageResponse, GetProductRestEndpointPageErrorBody]:
        """Gets a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
            include_raw_display_content: The query parameter to include raw display content.
            resource_owner_account_id: The account ID of the resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}"
            ),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductRestEndpointPageId", product_rest_endpoint_page_id),
            ],
            query_params=[
                param[str | None]("includeRawDisplayContent", include_raw_display_content),
                param[str | None]("resourceOwnerAccountId", resource_owner_account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProductRestEndpointPageResponse],
            error_mapper=get_product_rest_endpoint_page_error_mapper,
            request_options=request_options,
        )

    def list_product_rest_endpoint_pages(
        self,
        portal_product_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProductRestEndpointPagesResponse, ListProductRestEndpointPagesErrorBody]:
        """Lists the product REST endpoint pages of a portal product.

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
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productrestendpointpages"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            query_params=[
                param[str | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("resourceOwnerAccountId", resource_owner_account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProductRestEndpointPagesResponse],
            error_mapper=list_product_rest_endpoint_pages_error_mapper,
            request_options=request_options,
        )

    def update_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        body: (
            V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage
            | V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProductRestEndpointPageResponse, UpdateProductRestEndpointPageErrorBody]:
        """Updates a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}"
            ),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductRestEndpointPageId", product_rest_endpoint_page_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage
                    | V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProductRestEndpointPageResponse],
            error_mapper=update_product_rest_endpoint_page_error_mapper,
            request_options=request_options,
        )


class AsyncProductrestendpointpagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        *,
        body: (
            V2PortalproductsProductrestendpointpagesRequest | V2PortalproductsProductrestendpointpagesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProductRestEndpointPageResponse, CreateProductRestEndpointPageErrorBody]:
        """Creates a product REST endpoint page for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productrestendpointpages"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2PortalproductsProductrestendpointpagesRequest
                    | V2PortalproductsProductrestendpointpagesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProductRestEndpointPageResponse],
            error_mapper=create_product_rest_endpoint_page_error_mapper,
            request_options=request_options,
        )

    async def delete_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteProductRestEndpointPageErrorBody]:
        """Deletes a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}"
            ),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductRestEndpointPageId", product_rest_endpoint_page_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_product_rest_endpoint_page_error_mapper,
            request_options=request_options,
        )

    async def get_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        include_raw_display_content: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetProductRestEndpointPageResponse, GetProductRestEndpointPageErrorBody]:
        """Gets a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
            include_raw_display_content: The query parameter to include raw display content.
            resource_owner_account_id: The account ID of the resource owner of the portal product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}"
            ),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductRestEndpointPageId", product_rest_endpoint_page_id),
            ],
            query_params=[
                param[str | None]("includeRawDisplayContent", include_raw_display_content),
                param[str | None]("resourceOwnerAccountId", resource_owner_account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProductRestEndpointPageResponse],
            error_mapper=get_product_rest_endpoint_page_error_mapper,
            request_options=request_options,
        )

    async def list_product_rest_endpoint_pages(
        self,
        portal_product_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        resource_owner_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProductRestEndpointPagesResponse, ListProductRestEndpointPagesErrorBody]:
        """Lists the product REST endpoint pages of a portal product.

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
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/productrestendpointpages"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            query_params=[
                param[str | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("resourceOwnerAccountId", resource_owner_account_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProductRestEndpointPagesResponse],
            error_mapper=list_product_rest_endpoint_pages_error_mapper,
            request_options=request_options,
        )

    async def update_product_rest_endpoint_page(
        self,
        portal_product_id: str,
        product_rest_endpoint_page_id: str,
        *,
        body: (
            V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage
            | V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProductRestEndpointPageResponse, UpdateProductRestEndpointPageErrorBody]:
        """Updates a product REST endpoint page.

        Args:
            portal_product_id: The portal product identifier.
            product_rest_endpoint_page_id: The product REST endpoint identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}"
            ),
            path_params=[
                param[str]("PortalProductId", portal_product_id),
                param[str]("ProductRestEndpointPageId", product_rest_endpoint_page_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage
                    | V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProductRestEndpointPageResponse],
            error_mapper=update_product_rest_endpoint_page_error_mapper,
            request_options=request_options,
        )
