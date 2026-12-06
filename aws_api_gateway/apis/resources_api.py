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
from ..errors.create_resource_error import CreateResourceErrorBody, create_resource_error_mapper
from ..errors.delete_resource_error import DeleteResourceErrorBody, delete_resource_error_mapper
from ..errors.get_resource_error import GetResourceErrorBody, get_resource_error_mapper
from ..errors.get_resources_error import GetResourcesErrorBody, get_resources_error_mapper
from ..errors.update_resource_error import UpdateResourceErrorBody, update_resource_error_mapper
from ..models.resource import Resource
from ..models.resources import Resources
from ..models.restapis_resources_request import RestapisResourcesRequest, RestapisResourcesRequestDict
from ..models.restapis_resources_request_update_resource import (
    RestapisResourcesRequestUpdateResource,
    RestapisResourcesRequestUpdateResourceDict,
)
from ..server.server import Server


class ResourcesApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourcesApiWithRawResponse(client, server, auth)

    def create_resource(
        self,
        rest_api_id: str,
        parent_id: str,
        *,
        body: RestapisResourcesRequest | RestapisResourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Resource:
        """Creates a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            parent_id: The parent resource's identifier.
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
            self._with_raw_response.create_resource(rest_api_id, parent_id, body=body, request_options=request_options)
        )

    def delete_resource(
        self, rest_api_id: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier of the Resource resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_resource(rest_api_id, resource_id, request_options=request_options)
        )

    def get_resource(
        self,
        rest_api_id: str,
        resource_id: str,
        *,
        embed: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Resource:
        """Lists information about a resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier for the Resource resource.
            embed: A query parameter to retrieve the specified resources embedded in the returned Resource
                representation in the response. This embed parameter value is a list of comma-separated strings.
                Currently, the request supports only retrieval of the embedded Method resources this way. The query
                parameter value must be a single-valued list and contain the "methods" string. For example, GET
                /restapis/{restapi_id}/resources/{resource_id}?embed=methods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``UnauthorizedException | NotFoundException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_resource(rest_api_id, resource_id, embed=embed, request_options=request_options)
        )

    def get_resources(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        embed: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Resources:
        """Lists information about a collection of Resource resources.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            embed: A query parameter used to retrieve the specified resources embedded in the returned Resources
                resource in the response. This embed parameter value is a list of comma-separated strings. Currently,
                the request supports only retrieval of the embedded Method resources this way. The query parameter value
                must be a single-valued list and contain the "methods" string. For example, GET
                /restapis/{restapi_id}/resources?embed=methods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_resources(
                rest_api_id, position=position, limit=limit, embed=embed, request_options=request_options
            ),
        )

    def update_resource(
        self,
        rest_api_id: str,
        resource_id: str,
        *,
        body: RestapisResourcesRequestUpdateResource | RestapisResourcesRequestUpdateResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Resource:
        """Changes information about a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier of the Resource resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.update_resource(
                rest_api_id, resource_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ResourcesApiWithRawResponse:
        return self._with_raw_response


class AsyncResourcesApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourcesApiWithRawResponse(client, server, auth)

    async def create_resource(
        self,
        rest_api_id: str,
        parent_id: str,
        *,
        body: RestapisResourcesRequest | RestapisResourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Resource:
        """Creates a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            parent_id: The parent resource's identifier.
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
            await self._with_raw_response.create_resource(
                rest_api_id, parent_id, body=body, request_options=request_options
            ),
        )

    async def delete_resource(
        self, rest_api_id: str, resource_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier of the Resource resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource(rest_api_id, resource_id, request_options=request_options)
        )

    async def get_resource(
        self,
        rest_api_id: str,
        resource_id: str,
        *,
        embed: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Resource:
        """Lists information about a resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier for the Resource resource.
            embed: A query parameter to retrieve the specified resources embedded in the returned Resource
                representation in the response. This embed parameter value is a list of comma-separated strings.
                Currently, the request supports only retrieval of the embedded Method resources this way. The query
                parameter value must be a single-valued list and contain the "methods" string. For example, GET
                /restapis/{restapi_id}/resources/{resource_id}?embed=methods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``UnauthorizedException | NotFoundException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource(
                rest_api_id, resource_id, embed=embed, request_options=request_options
            ),
        )

    async def get_resources(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        embed: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Resources:
        """Lists information about a collection of Resource resources.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            embed: A query parameter used to retrieve the specified resources embedded in the returned Resources
                resource in the response. This embed parameter value is a list of comma-separated strings. Currently,
                the request supports only retrieval of the embedded Method resources this way. The query parameter value
                must be a single-valued list and contain the "methods" string. For example, GET
                /restapis/{restapi_id}/resources?embed=methods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_resources(
                rest_api_id, position=position, limit=limit, embed=embed, request_options=request_options
            ),
        )

    async def update_resource(
        self,
        rest_api_id: str,
        resource_id: str,
        *,
        body: RestapisResourcesRequestUpdateResource | RestapisResourcesRequestUpdateResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Resource:
        """Changes information about a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier of the Resource resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_resource(
                rest_api_id, resource_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncResourcesApiWithRawResponse:
        return self._with_raw_response


class ResourcesApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_resource(
        self,
        rest_api_id: str,
        parent_id: str,
        *,
        body: RestapisResourcesRequest | RestapisResourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Resource, CreateResourceErrorBody]:
        """Creates a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            parent_id: The parent resource's identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/resources/{parentId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("parentId", parent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisResourcesRequest | RestapisResourcesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Resource],
            error_mapper=create_resource_error_mapper,
            request_options=request_options,
        )

    def delete_resource(
        self, rest_api_id: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteResourceErrorBody]:
        """Deletes a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier of the Resource resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("resourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_resource_error_mapper,
            request_options=request_options,
        )

    def get_resource(
        self,
        rest_api_id: str,
        resource_id: str,
        *,
        embed: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Resource, GetResourceErrorBody]:
        """Lists information about a resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier for the Resource resource.
            embed: A query parameter to retrieve the specified resources embedded in the returned Resource
                representation in the response. This embed parameter value is a list of comma-separated strings.
                Currently, the request supports only retrieval of the embedded Method resources this way. The query
                parameter value must be a single-valued list and contain the "methods" string. For example, GET
                /restapis/{restapi_id}/resources/{resource_id}?embed=methods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("resourceId", resource_id)],
            query_params=[param[list[str] | None]("embed", embed)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Resource],
            error_mapper=get_resource_error_mapper,
            request_options=request_options,
        )

    def get_resources(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        embed: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Resources, GetResourcesErrorBody]:
        """Lists information about a collection of Resource resources.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            embed: A query parameter used to retrieve the specified resources embedded in the returned Resources
                resource in the response. This embed parameter value is a list of comma-separated strings. Currently,
                the request supports only retrieval of the embedded Method resources this way. The query parameter value
                must be a single-valued list and contain the "methods" string. For example, GET
                /restapis/{restapi_id}/resources?embed=methods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/resources"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[list[str] | None]("embed", embed),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Resources],
            error_mapper=get_resources_error_mapper,
            request_options=request_options,
        )

    def update_resource(
        self,
        rest_api_id: str,
        resource_id: str,
        *,
        body: RestapisResourcesRequestUpdateResource | RestapisResourcesRequestUpdateResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Resource, UpdateResourceErrorBody]:
        """Changes information about a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier of the Resource resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("resourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisResourcesRequestUpdateResource | RestapisResourcesRequestUpdateResourceDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Resource],
            error_mapper=update_resource_error_mapper,
            request_options=request_options,
        )


class AsyncResourcesApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_resource(
        self,
        rest_api_id: str,
        parent_id: str,
        *,
        body: RestapisResourcesRequest | RestapisResourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Resource, CreateResourceErrorBody]:
        """Creates a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            parent_id: The parent resource's identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/resources/{parentId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("parentId", parent_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisResourcesRequest | RestapisResourcesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Resource],
            error_mapper=create_resource_error_mapper,
            request_options=request_options,
        )

    async def delete_resource(
        self, rest_api_id: str, resource_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteResourceErrorBody]:
        """Deletes a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier of the Resource resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("resourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_resource_error_mapper,
            request_options=request_options,
        )

    async def get_resource(
        self,
        rest_api_id: str,
        resource_id: str,
        *,
        embed: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Resource, GetResourceErrorBody]:
        """Lists information about a resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier for the Resource resource.
            embed: A query parameter to retrieve the specified resources embedded in the returned Resource
                representation in the response. This embed parameter value is a list of comma-separated strings.
                Currently, the request supports only retrieval of the embedded Method resources this way. The query
                parameter value must be a single-valued list and contain the "methods" string. For example, GET
                /restapis/{restapi_id}/resources/{resource_id}?embed=methods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("resourceId", resource_id)],
            query_params=[param[list[str] | None]("embed", embed)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Resource],
            error_mapper=get_resource_error_mapper,
            request_options=request_options,
        )

    async def get_resources(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        embed: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Resources, GetResourcesErrorBody]:
        """Lists information about a collection of Resource resources.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            embed: A query parameter used to retrieve the specified resources embedded in the returned Resources
                resource in the response. This embed parameter value is a list of comma-separated strings. Currently,
                the request supports only retrieval of the embedded Method resources this way. The query parameter value
                must be a single-valued list and contain the "methods" string. For example, GET
                /restapis/{restapi_id}/resources?embed=methods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/resources"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[list[str] | None]("embed", embed),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Resources],
            error_mapper=get_resources_error_mapper,
            request_options=request_options,
        )

    async def update_resource(
        self,
        rest_api_id: str,
        resource_id: str,
        *,
        body: RestapisResourcesRequestUpdateResource | RestapisResourcesRequestUpdateResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Resource, UpdateResourceErrorBody]:
        """Changes information about a Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The identifier of the Resource resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("resourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisResourcesRequestUpdateResource | RestapisResourcesRequestUpdateResourceDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Resource],
            error_mapper=update_resource_error_mapper,
            request_options=request_options,
        )
