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
from ..errors.create_vpc_link1_error import CreateVpcLink1ErrorBody, create_vpc_link1_error_mapper
from ..errors.create_vpc_link_error import CreateVpcLinkErrorBody, create_vpc_link_error_mapper
from ..errors.delete_vpc_link1_error import DeleteVpcLink1ErrorBody, delete_vpc_link1_error_mapper
from ..errors.delete_vpc_link_error import DeleteVpcLinkErrorBody, delete_vpc_link_error_mapper
from ..errors.get_vpc_link1_error import GetVpcLink1ErrorBody, get_vpc_link1_error_mapper
from ..errors.get_vpc_link_error import GetVpcLinkErrorBody, get_vpc_link_error_mapper
from ..errors.get_vpc_links_amazon_api_gateway_vpclinks_api_error import (
    GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody,
    get_vpc_links_amazon_api_gateway_vpclinks_api_error_mapper,
)
from ..errors.get_vpc_links_error import GetVpcLinksErrorBody, get_vpc_links_error_mapper
from ..errors.update_vpc_link1_error import UpdateVpcLink1ErrorBody, update_vpc_link1_error_mapper
from ..errors.update_vpc_link_error import UpdateVpcLinkErrorBody, update_vpc_link_error_mapper
from ..models.create_vpc_link_response import CreateVpcLinkResponse
from ..models.get_vpc_link_response import GetVpcLinkResponse
from ..models.get_vpc_links_response import GetVpcLinksResponse
from ..models.update_vpc_link_response import UpdateVpcLinkResponse
from ..models.v2_vpclinks_request import V2VpclinksRequest, V2VpclinksRequestDict
from ..models.v2_vpclinks_request_update_vpc_link import (
    V2VpclinksRequestUpdateVpcLink,
    V2VpclinksRequestUpdateVpcLinkDict,
)
from ..models.vpc_link import VpcLink
from ..models.vpc_links import VpcLinks
from ..models.vpclinks_request import VpclinksRequest, VpclinksRequestDict
from ..models.vpclinks_request_update_vpc_link import VpclinksRequestUpdateVpcLink, VpclinksRequestUpdateVpcLinkDict
from ..server.server import Server


class VpclinksApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpclinksApiWithRawResponse(client, server, auth)

    def create_vpc_link(
        self,
        *,
        body: VpclinksRequest | VpclinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> VpcLink:
        """Creates a VPC link, under the caller's account in a selected region, in an asynchronous operation that
        typically takes 2-4 minutes to complete and become operational. The caller must have permissions to create and
        update VPC Endpoint services.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | ConflictException |
                LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.create_vpc_link(body=body, request_options=request_options))

    def create_vpc_link1(
        self,
        *,
        body: V2VpclinksRequest | V2VpclinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateVpcLinkResponse:
        """Creates a VPC link.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException TooManyRequestsException ``error`` is ``ApigatewayBadRequestException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.create_vpc_link1(body=body, request_options=request_options))

    def delete_vpc_link(self, vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes an existing VpcLink of a specified identifier.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_vpc_link(vpc_link_id, request_options=request_options))

    def delete_vpc_link1(
        self, vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_vpc_link1(vpc_link_id, request_options=request_options))

    def get_vpc_link(self, vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None) -> VpcLink:
        """Gets a specified VPC link under the caller's account in a region.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.get_vpc_link(vpc_link_id, request_options=request_options))

    def get_vpc_link1(
        self, vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetVpcLinkResponse:
        """Gets a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.get_vpc_link1(vpc_link_id, request_options=request_options))

    def get_vpc_links(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> VpcLinks:
        """Gets the VpcLinks collection under the caller's account in a selected region.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_vpc_links(position=position, limit=limit, request_options=request_options)
        )

    def get_vpc_links_amazon_api_gateway_vpclinks_api(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetVpcLinksResponse:
        """Gets a collection of VPC links.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException TooManyRequestsException ``error`` is ``ApigatewayBadRequestException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_vpc_links_amazon_api_gateway_vpclinks_api(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_vpc_link(
        self,
        vpc_link_id: str,
        *,
        body: VpclinksRequestUpdateVpcLink | VpclinksRequestUpdateVpcLinkDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> VpcLink:
        """Updates an existing VpcLink of a specified identifier.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.update_vpc_link(vpc_link_id, body=body, request_options=request_options))

    def update_vpc_link1(
        self,
        vpc_link_id: str,
        *,
        body: V2VpclinksRequestUpdateVpcLink | V2VpclinksRequestUpdateVpcLinkDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateVpcLinkResponse:
        """Updates a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.update_vpc_link1(vpc_link_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> VpclinksApiWithRawResponse:
        return self._with_raw_response


class AsyncVpclinksApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpclinksApiWithRawResponse(client, server, auth)

    async def create_vpc_link(
        self,
        *,
        body: VpclinksRequest | VpclinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> VpcLink:
        """Creates a VPC link, under the caller's account in a selected region, in an asynchronous operation that
        typically takes 2-4 minutes to complete and become operational. The caller must have permissions to create and
        update VPC Endpoint services.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | ConflictException |
                LimitExceededException | RawError``."""
        return unwrap(await self._with_raw_response.create_vpc_link(body=body, request_options=request_options))

    async def create_vpc_link1(
        self,
        *,
        body: V2VpclinksRequest | V2VpclinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateVpcLinkResponse:
        """Creates a VPC link.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException TooManyRequestsException ``error`` is ``ApigatewayBadRequestException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.create_vpc_link1(body=body, request_options=request_options))

    async def delete_vpc_link(
        self, vpc_link_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an existing VpcLink of a specified identifier.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.delete_vpc_link(vpc_link_id, request_options=request_options))

    async def delete_vpc_link1(
        self, vpc_link_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.delete_vpc_link1(vpc_link_id, request_options=request_options))

    async def get_vpc_link(
        self, vpc_link_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> VpcLink:
        """Gets a specified VPC link under the caller's account in a region.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_vpc_link(vpc_link_id, request_options=request_options))

    async def get_vpc_link1(
        self, vpc_link_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetVpcLinkResponse:
        """Gets a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.get_vpc_link1(vpc_link_id, request_options=request_options))

    async def get_vpc_links(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> VpcLinks:
        """Gets the VpcLinks collection under the caller's account in a selected region.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_vpc_links(position=position, limit=limit, request_options=request_options)
        )

    async def get_vpc_links_amazon_api_gateway_vpclinks_api(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetVpcLinksResponse:
        """Gets a collection of VPC links.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException TooManyRequestsException ``error`` is ``ApigatewayBadRequestException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_vpc_links_amazon_api_gateway_vpclinks_api(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_vpc_link(
        self,
        vpc_link_id: str,
        *,
        body: VpclinksRequestUpdateVpcLink | VpclinksRequestUpdateVpcLinkDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> VpcLink:
        """Updates an existing VpcLink of a specified identifier.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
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
            await self._with_raw_response.update_vpc_link(vpc_link_id, body=body, request_options=request_options)
        )

    async def update_vpc_link1(
        self,
        vpc_link_id: str,
        *,
        body: V2VpclinksRequestUpdateVpcLink | V2VpclinksRequestUpdateVpcLinkDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateVpcLinkResponse:
        """Updates a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_vpc_link1(vpc_link_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVpclinksApiWithRawResponse:
        return self._with_raw_response


class VpclinksApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpc_link(
        self,
        *,
        body: VpclinksRequest | VpclinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[VpcLink, CreateVpcLinkErrorBody]:
        """Creates a VPC link, under the caller's account in a selected region, in an asynchronous operation that
        typically takes 2-4 minutes to complete and become operational. The caller must have permissions to create and
        update VPC Endpoint services.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/vpclinks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VpclinksRequest | VpclinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[VpcLink],
            error_mapper=create_vpc_link_error_mapper,
            request_options=request_options,
        )

    def create_vpc_link1(
        self,
        *,
        body: V2VpclinksRequest | V2VpclinksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVpcLinkResponse, CreateVpcLink1ErrorBody]:
        """Creates a VPC link.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/vpclinks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2VpclinksRequest | V2VpclinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateVpcLinkResponse],
            error_mapper=create_vpc_link1_error_mapper,
            request_options=request_options,
        )

    def delete_vpc_link(
        self, vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteVpcLinkErrorBody]:
        """Deletes an existing VpcLink of a specified identifier.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/vpclinks/{vpcLinkId}"),
            path_params=[param[str]("vpcLinkId", vpc_link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_vpc_link_error_mapper,
            request_options=request_options,
        )

    def delete_vpc_link1(
        self, vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteVpcLink1ErrorBody]:
        """Deletes a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/vpclinks/{VpcLinkId}"),
            path_params=[param[str]("VpcLinkId", vpc_link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_vpc_link1_error_mapper,
            request_options=request_options,
        )

    def get_vpc_link(
        self, vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[VpcLink, GetVpcLinkErrorBody]:
        """Gets a specified VPC link under the caller's account in a region.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/vpclinks/{vpcLinkId}"),
            path_params=[param[str]("vpcLinkId", vpc_link_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[VpcLink],
            error_mapper=get_vpc_link_error_mapper,
            request_options=request_options,
        )

    def get_vpc_link1(
        self, vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetVpcLinkResponse, GetVpcLink1ErrorBody]:
        """Gets a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/vpclinks/{VpcLinkId}"),
            path_params=[param[str]("VpcLinkId", vpc_link_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetVpcLinkResponse],
            error_mapper=get_vpc_link1_error_mapper,
            request_options=request_options,
        )

    def get_vpc_links(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[VpcLinks, GetVpcLinksErrorBody]:
        """Gets the VpcLinks collection under the caller's account in a selected region.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/vpclinks"),
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[VpcLinks],
            error_mapper=get_vpc_links_error_mapper,
            request_options=request_options,
        )

    def get_vpc_links_amazon_api_gateway_vpclinks_api(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetVpcLinksResponse, GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody]:
        """Gets a collection of VPC links.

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
            url_template=self._server.default("/v2/vpclinks"),
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetVpcLinksResponse],
            error_mapper=get_vpc_links_amazon_api_gateway_vpclinks_api_error_mapper,
            request_options=request_options,
        )

    def update_vpc_link(
        self,
        vpc_link_id: str,
        *,
        body: VpclinksRequestUpdateVpcLink | VpclinksRequestUpdateVpcLinkDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[VpcLink, UpdateVpcLinkErrorBody]:
        """Updates an existing VpcLink of a specified identifier.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/vpclinks/{vpcLinkId}"),
            path_params=[param[str]("vpcLinkId", vpc_link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VpclinksRequestUpdateVpcLink | VpclinksRequestUpdateVpcLinkDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[VpcLink],
            error_mapper=update_vpc_link_error_mapper,
            request_options=request_options,
        )

    def update_vpc_link1(
        self,
        vpc_link_id: str,
        *,
        body: V2VpclinksRequestUpdateVpcLink | V2VpclinksRequestUpdateVpcLinkDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVpcLinkResponse, UpdateVpcLink1ErrorBody]:
        """Updates a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/vpclinks/{VpcLinkId}"),
            path_params=[param[str]("VpcLinkId", vpc_link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2VpclinksRequestUpdateVpcLink | V2VpclinksRequestUpdateVpcLinkDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateVpcLinkResponse],
            error_mapper=update_vpc_link1_error_mapper,
            request_options=request_options,
        )


class AsyncVpclinksApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_vpc_link(
        self,
        *,
        body: VpclinksRequest | VpclinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[VpcLink, CreateVpcLinkErrorBody]:
        """Creates a VPC link, under the caller's account in a selected region, in an asynchronous operation that
        typically takes 2-4 minutes to complete and become operational. The caller must have permissions to create and
        update VPC Endpoint services.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/vpclinks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VpclinksRequest | VpclinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[VpcLink],
            error_mapper=create_vpc_link_error_mapper,
            request_options=request_options,
        )

    async def create_vpc_link1(
        self,
        *,
        body: V2VpclinksRequest | V2VpclinksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVpcLinkResponse, CreateVpcLink1ErrorBody]:
        """Creates a VPC link.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/vpclinks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2VpclinksRequest | V2VpclinksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateVpcLinkResponse],
            error_mapper=create_vpc_link1_error_mapper,
            request_options=request_options,
        )

    async def delete_vpc_link(
        self, vpc_link_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteVpcLinkErrorBody]:
        """Deletes an existing VpcLink of a specified identifier.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/vpclinks/{vpcLinkId}"),
            path_params=[param[str]("vpcLinkId", vpc_link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_vpc_link_error_mapper,
            request_options=request_options,
        )

    async def delete_vpc_link1(
        self, vpc_link_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteVpcLink1ErrorBody]:
        """Deletes a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/vpclinks/{VpcLinkId}"),
            path_params=[param[str]("VpcLinkId", vpc_link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_vpc_link1_error_mapper,
            request_options=request_options,
        )

    async def get_vpc_link(
        self, vpc_link_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[VpcLink, GetVpcLinkErrorBody]:
        """Gets a specified VPC link under the caller's account in a region.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/vpclinks/{vpcLinkId}"),
            path_params=[param[str]("vpcLinkId", vpc_link_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[VpcLink],
            error_mapper=get_vpc_link_error_mapper,
            request_options=request_options,
        )

    async def get_vpc_link1(
        self, vpc_link_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetVpcLinkResponse, GetVpcLink1ErrorBody]:
        """Gets a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/vpclinks/{VpcLinkId}"),
            path_params=[param[str]("VpcLinkId", vpc_link_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetVpcLinkResponse],
            error_mapper=get_vpc_link1_error_mapper,
            request_options=request_options,
        )

    async def get_vpc_links(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[VpcLinks, GetVpcLinksErrorBody]:
        """Gets the VpcLinks collection under the caller's account in a selected region.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/vpclinks"),
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[VpcLinks],
            error_mapper=get_vpc_links_error_mapper,
            request_options=request_options,
        )

    async def get_vpc_links_amazon_api_gateway_vpclinks_api(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetVpcLinksResponse, GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody]:
        """Gets a collection of VPC links.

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
            url_template=self._server.default("/v2/vpclinks"),
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetVpcLinksResponse],
            error_mapper=get_vpc_links_amazon_api_gateway_vpclinks_api_error_mapper,
            request_options=request_options,
        )

    async def update_vpc_link(
        self,
        vpc_link_id: str,
        *,
        body: VpclinksRequestUpdateVpcLink | VpclinksRequestUpdateVpcLinkDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[VpcLink, UpdateVpcLinkErrorBody]:
        """Updates an existing VpcLink of a specified identifier.

        Args:
            vpc_link_id: The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/vpclinks/{vpcLinkId}"),
            path_params=[param[str]("vpcLinkId", vpc_link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VpclinksRequestUpdateVpcLink | VpclinksRequestUpdateVpcLinkDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[VpcLink],
            error_mapper=update_vpc_link_error_mapper,
            request_options=request_options,
        )

    async def update_vpc_link1(
        self,
        vpc_link_id: str,
        *,
        body: V2VpclinksRequestUpdateVpcLink | V2VpclinksRequestUpdateVpcLinkDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVpcLinkResponse, UpdateVpcLink1ErrorBody]:
        """Updates a VPC link.

        Args:
            vpc_link_id: The ID of the VPC link.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/vpclinks/{VpcLinkId}"),
            path_params=[param[str]("VpcLinkId", vpc_link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2VpclinksRequestUpdateVpcLink | V2VpclinksRequestUpdateVpcLinkDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateVpcLinkResponse],
            error_mapper=update_vpc_link1_error_mapper,
            request_options=request_options,
        )
