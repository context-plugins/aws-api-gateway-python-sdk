from __future__ import annotations

from typing import Any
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
from ..errors.delete_portal_product_sharing_policy_error import (
    DeletePortalProductSharingPolicyErrorBody,
    delete_portal_product_sharing_policy_error_mapper,
)
from ..errors.get_portal_product_sharing_policy_error import (
    GetPortalProductSharingPolicyErrorBody,
    get_portal_product_sharing_policy_error_mapper,
)
from ..errors.put_portal_product_sharing_policy_error import (
    PutPortalProductSharingPolicyErrorBody,
    put_portal_product_sharing_policy_error_mapper,
)
from ..models.get_portal_product_sharing_policy_response import GetPortalProductSharingPolicyResponse
from ..models.v2_portalproducts_sharingpolicy_request import (
    V2PortalproductsSharingpolicyRequest,
    V2PortalproductsSharingpolicyRequestDict,
)
from ..server.server import Server


class Sharingpolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SharingpolicyWithRawResponse(client, server, auth)

    def delete_portal_product_sharing_policy(
        self, portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the sharing policy for a portal product.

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
            self._with_raw_response.delete_portal_product_sharing_policy(
                portal_product_id, request_options=request_options
            ),
        )

    def get_portal_product_sharing_policy(
        self, portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPortalProductSharingPolicyResponse:
        """Gets the sharing policy for a portal product.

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
            self._with_raw_response.get_portal_product_sharing_policy(
                portal_product_id, request_options=request_options
            ),
        )

    def put_portal_product_sharing_policy(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsSharingpolicyRequest | V2PortalproductsSharingpolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the sharing policy for a portal product.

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
            self._with_raw_response.put_portal_product_sharing_policy(
                portal_product_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SharingpolicyWithRawResponse:
        return self._with_raw_response


class AsyncSharingpolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSharingpolicyWithRawResponse(client, server, auth)

    async def delete_portal_product_sharing_policy(
        self, portal_product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the sharing policy for a portal product.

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
            await self._with_raw_response.delete_portal_product_sharing_policy(
                portal_product_id, request_options=request_options
            ),
        )

    async def get_portal_product_sharing_policy(
        self, portal_product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPortalProductSharingPolicyResponse:
        """Gets the sharing policy for a portal product.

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
            await self._with_raw_response.get_portal_product_sharing_policy(
                portal_product_id, request_options=request_options
            ),
        )

    async def put_portal_product_sharing_policy(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsSharingpolicyRequest | V2PortalproductsSharingpolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the sharing policy for a portal product.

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
            await self._with_raw_response.put_portal_product_sharing_policy(
                portal_product_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSharingpolicyWithRawResponse:
        return self._with_raw_response


class SharingpolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_portal_product_sharing_policy(
        self, portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePortalProductSharingPolicyErrorBody]:
        """Deletes the sharing policy for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/sharingpolicy"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_portal_product_sharing_policy_error_mapper,
            request_options=request_options,
        )

    def get_portal_product_sharing_policy(
        self, portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPortalProductSharingPolicyResponse, GetPortalProductSharingPolicyErrorBody]:
        """Gets the sharing policy for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/sharingpolicy"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPortalProductSharingPolicyResponse],
            error_mapper=get_portal_product_sharing_policy_error_mapper,
            request_options=request_options,
        )

    def put_portal_product_sharing_policy(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsSharingpolicyRequest | V2PortalproductsSharingpolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutPortalProductSharingPolicyErrorBody]:
        """Updates the sharing policy for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/sharingpolicy"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalproductsSharingpolicyRequest | V2PortalproductsSharingpolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_portal_product_sharing_policy_error_mapper,
            request_options=request_options,
        )


class AsyncSharingpolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_portal_product_sharing_policy(
        self, portal_product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePortalProductSharingPolicyErrorBody]:
        """Deletes the sharing policy for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/sharingpolicy"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_portal_product_sharing_policy_error_mapper,
            request_options=request_options,
        )

    async def get_portal_product_sharing_policy(
        self, portal_product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPortalProductSharingPolicyResponse, GetPortalProductSharingPolicyErrorBody]:
        """Gets the sharing policy for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/sharingpolicy"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPortalProductSharingPolicyResponse],
            error_mapper=get_portal_product_sharing_policy_error_mapper,
            request_options=request_options,
        )

    async def put_portal_product_sharing_policy(
        self,
        portal_product_id: str,
        *,
        body: V2PortalproductsSharingpolicyRequest | V2PortalproductsSharingpolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutPortalProductSharingPolicyErrorBody]:
        """Updates the sharing policy for a portal product.

        Args:
            portal_product_id: The portal product identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/portalproducts/{PortalProductId}/sharingpolicy"),
            path_params=[param[str]("PortalProductId", portal_product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalproductsSharingpolicyRequest | V2PortalproductsSharingpolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_portal_product_sharing_policy_error_mapper,
            request_options=request_options,
        )
