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
    json_decoder,
    param,
    unwrap,
)
from ..errors.flush_stage_authorizers_cache_error import (
    FlushStageAuthorizersCacheErrorBody,
    flush_stage_authorizers_cache_error_mapper,
)
from ..errors.flush_stage_cache_error import FlushStageCacheErrorBody, flush_stage_cache_error_mapper
from ..errors.reset_authorizers_cache_error import ResetAuthorizersCacheErrorBody, reset_authorizers_cache_error_mapper
from ..server.server import Server


class Cache:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CacheWithRawResponse(client, server, auth)

    def flush_stage_authorizers_cache(
        self, rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Flushes all authorizer cache entries on a stage.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the stage to flush.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.flush_stage_authorizers_cache(
                rest_api_id, stage_name, request_options=request_options
            ),
        )

    def flush_stage_cache(
        self, rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Flushes a stage's cache.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the stage to flush its cache.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.flush_stage_cache(rest_api_id, stage_name, request_options=request_options)
        )

    def reset_authorizers_cache(
        self, api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Resets all authorizer cache entries on a stage. Supported only for HTTP APIs.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores,
                or be $default. Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.reset_authorizers_cache(api_id, stage_name, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CacheWithRawResponse:
        return self._with_raw_response


class AsyncCache:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCacheWithRawResponse(client, server, auth)

    async def flush_stage_authorizers_cache(
        self, rest_api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Flushes all authorizer cache entries on a stage.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the stage to flush.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.flush_stage_authorizers_cache(
                rest_api_id, stage_name, request_options=request_options
            ),
        )

    async def flush_stage_cache(
        self, rest_api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Flushes a stage's cache.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the stage to flush its cache.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.flush_stage_cache(rest_api_id, stage_name, request_options=request_options)
        )

    async def reset_authorizers_cache(
        self, api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Resets all authorizer cache entries on a stage. Supported only for HTTP APIs.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores,
                or be $default. Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.reset_authorizers_cache(api_id, stage_name, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCacheWithRawResponse:
        return self._with_raw_response


class CacheWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def flush_stage_authorizers_cache(
        self, rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, FlushStageAuthorizersCacheErrorBody]:
        """Flushes all authorizer cache entries on a stage.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the stage to flush.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}/cache/authorizers"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("stageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=flush_stage_authorizers_cache_error_mapper,
            request_options=request_options,
        )

    def flush_stage_cache(
        self, rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, FlushStageCacheErrorBody]:
        """Flushes a stage's cache.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the stage to flush its cache.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}/cache/data"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("stageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=flush_stage_cache_error_mapper,
            request_options=request_options,
        )

    def reset_authorizers_cache(
        self, api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, ResetAuthorizersCacheErrorBody]:
        """Resets all authorizer cache entries on a stage. Supported only for HTTP APIs.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores,
                or be $default. Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}/cache/authorizers"),
            path_params=[param[str]("ApiId", api_id), param[str]("StageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=reset_authorizers_cache_error_mapper,
            request_options=request_options,
        )


class AsyncCacheWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def flush_stage_authorizers_cache(
        self, rest_api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, FlushStageAuthorizersCacheErrorBody]:
        """Flushes all authorizer cache entries on a stage.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the stage to flush.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}/cache/authorizers"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("stageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=flush_stage_authorizers_cache_error_mapper,
            request_options=request_options,
        )

    async def flush_stage_cache(
        self, rest_api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, FlushStageCacheErrorBody]:
        """Flushes a stage's cache.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the stage to flush its cache.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}/cache/data"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("stageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=flush_stage_cache_error_mapper,
            request_options=request_options,
        )

    async def reset_authorizers_cache(
        self, api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, ResetAuthorizersCacheErrorBody]:
        """Resets all authorizer cache entries on a stage. Supported only for HTTP APIs.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores,
                or be $default. Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}/cache/authorizers"),
            path_params=[param[str]("ApiId", api_id), param[str]("StageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=reset_authorizers_cache_error_mapper,
            request_options=request_options,
        )
