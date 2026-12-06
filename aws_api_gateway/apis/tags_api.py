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
from ..errors.get_tags_amazon_api_gateway_tags_api_error import (
    GetTagsAmazonApiGatewayTagsApiErrorBody,
    get_tags_amazon_api_gateway_tags_api_error_mapper,
)
from ..errors.get_tags_error import GetTagsErrorBody, get_tags_error_mapper
from ..errors.tag_resource1_error import TagResource1ErrorBody, tag_resource1_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource1_error import UntagResource1ErrorBody, untag_resource1_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.get_tags_response import GetTagsResponse
from ..models.tags import Tags
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..models.v2_tags_request import V2TagsRequest, V2TagsRequestDict
from ..server.server import Server


class TagsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsApiWithRawResponse(client, server, auth)

    def get_tags(
        self,
        resource_arn: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Tags:
        """Gets the Tags collection for a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            position: (Not currently supported) The current pagination position in the paged result set.
            limit: (Not currently supported) The maximum number of returned results per page. The default value is 25
                and the maximum value is 500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_tags(
                resource_arn, position=position, limit=limit, request_options=request_options
            ),
        )

    def get_tags_amazon_api_gateway_tags_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTagsResponse:
        """Gets a collection of Tag resources.

        Args:
            resource_arn: The resource ARN for the tag.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_tags_amazon_api_gateway_tags_api(resource_arn, request_options=request_options)
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Adds or updates a tag on a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options))

    def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: V2TagsRequest | V2TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates a new Tag resource to represent a tag.

        Args:
            resource_arn: The resource ARN for the tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource1(resource_arn, body=body, request_options=request_options))

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Removes a tag from a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            tag_keys: The Tag keys to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options))

    def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Tag.

        Args:
            resource_arn: The resource ARN for the tag.
            tag_keys: The Tag keys to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource1(resource_arn, tag_keys, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsApiWithRawResponse:
        return self._with_raw_response


class AsyncTagsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsApiWithRawResponse(client, server, auth)

    async def get_tags(
        self,
        resource_arn: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Tags:
        """Gets the Tags collection for a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            position: (Not currently supported) The current pagination position in the paged result set.
            limit: (Not currently supported) The maximum number of returned results per page. The default value is 25
                and the maximum value is 500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_tags(
                resource_arn, position=position, limit=limit, request_options=request_options
            ),
        )

    async def get_tags_amazon_api_gateway_tags_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTagsResponse:
        """Gets a collection of Tag resources.

        Args:
            resource_arn: The resource ARN for the tag.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_tags_amazon_api_gateway_tags_api(
                resource_arn, request_options=request_options
            ),
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Adds or updates a tag on a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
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
            await self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options)
        )

    async def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: V2TagsRequest | V2TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates a new Tag resource to represent a tag.

        Args:
            resource_arn: The resource ARN for the tag.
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
            await self._with_raw_response.tag_resource1(resource_arn, body=body, request_options=request_options)
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Removes a tag from a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            tag_keys: The Tag keys to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options)
        )

    async def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Tag.

        Args:
            resource_arn: The resource ARN for the tag.
            tag_keys: The Tag keys to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource1(resource_arn, tag_keys, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTagsApiWithRawResponse:
        return self._with_raw_response


class TagsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_tags(
        self,
        resource_arn: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Tags, GetTagsErrorBody]:
        """Gets the Tags collection for a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            position: (Not currently supported) The current pagination position in the paged result set.
            limit: (Not currently supported) The maximum number of returned results per page. The default value is 25
                and the maximum value is 500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Tags],
            error_mapper=get_tags_error_mapper,
            request_options=request_options,
        )

    def get_tags_amazon_api_gateway_tags_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTagsResponse, GetTagsAmazonApiGatewayTagsApiErrorBody]:
        """Gets a collection of Tag resources.

        Args:
            resource_arn: The resource ARN for the tag.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTagsResponse],
            error_mapper=get_tags_amazon_api_gateway_tags_api_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResourceErrorBody]:
        """Adds or updates a tag on a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: V2TagsRequest | V2TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource1ErrorBody]:
        """Creates a new Tag resource to represent a tag.

        Args:
            resource_arn: The resource ARN for the tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2TagsRequest | V2TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource1_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResourceErrorBody]:
        """Removes a tag from a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            tag_keys: The Tag keys to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResource1ErrorBody]:
        """Deletes a Tag.

        Args:
            resource_arn: The resource ARN for the tag.
            tag_keys: The Tag keys to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=untag_resource1_error_mapper,
            request_options=request_options,
        )


class AsyncTagsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_tags(
        self,
        resource_arn: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Tags, GetTagsErrorBody]:
        """Gets the Tags collection for a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            position: (Not currently supported) The current pagination position in the paged result set.
            limit: (Not currently supported) The maximum number of returned results per page. The default value is 25
                and the maximum value is 500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Tags],
            error_mapper=get_tags_error_mapper,
            request_options=request_options,
        )

    async def get_tags_amazon_api_gateway_tags_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTagsResponse, GetTagsAmazonApiGatewayTagsApiErrorBody]:
        """Gets a collection of Tag resources.

        Args:
            resource_arn: The resource ARN for the tag.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTagsResponse],
            error_mapper=get_tags_amazon_api_gateway_tags_api_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResourceErrorBody]:
        """Adds or updates a tag on a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource1(
        self,
        resource_arn: str,
        *,
        body: V2TagsRequest | V2TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource1ErrorBody]:
        """Creates a new Tag resource to represent a tag.

        Args:
            resource_arn: The resource ARN for the tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2TagsRequest | V2TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource1_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResourceErrorBody]:
        """Removes a tag from a given resource.

        Args:
            resource_arn: The ARN of a resource that can be tagged.
            tag_keys: The Tag keys to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResource1ErrorBody]:
        """Deletes a Tag.

        Args:
            resource_arn: The resource ARN for the tag.
            tag_keys: The Tag keys to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=untag_resource1_error_mapper,
            request_options=request_options,
        )
