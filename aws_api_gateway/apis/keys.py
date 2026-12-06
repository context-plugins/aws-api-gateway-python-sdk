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
from ..errors.create_usage_plan_key_error import CreateUsagePlanKeyErrorBody, create_usage_plan_key_error_mapper
from ..errors.delete_usage_plan_key_error import DeleteUsagePlanKeyErrorBody, delete_usage_plan_key_error_mapper
from ..errors.get_usage_plan_key_error import GetUsagePlanKeyErrorBody, get_usage_plan_key_error_mapper
from ..errors.get_usage_plan_keys_error import GetUsagePlanKeysErrorBody, get_usage_plan_keys_error_mapper
from ..models.usage_plan_key import UsagePlanKey
from ..models.usage_plan_keys import UsagePlanKeys
from ..models.usageplans_keys_request import UsageplansKeysRequest, UsageplansKeysRequestDict
from ..server.server import Server


class Keys:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = KeysWithRawResponse(client, server, auth)

    def create_usage_plan_key(
        self,
        usage_plan_id: str,
        *,
        body: UsageplansKeysRequest | UsageplansKeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsagePlanKey:
        """Creates a usage plan key for adding an existing API key to a usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-created
                UsagePlanKey resource representing a plan customer.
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
            self._with_raw_response.create_usage_plan_key(usage_plan_id, body=body, request_options=request_options)
        )

    def delete_usage_plan_key(
        self, usage_plan_id: str, key_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a usage plan key and remove the underlying API key from the associated usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-deleted
                UsagePlanKey resource representing a plan customer.
            key_id: The Id of the UsagePlanKey resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_usage_plan_key(usage_plan_id, key_id, request_options=request_options)
        )

    def get_usage_plan_key(
        self, usage_plan_id: str, key_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> UsagePlanKey:
        """Gets a usage plan key of a given key identifier.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved
                UsagePlanKey resource representing a plan customer.
            key_id: The key Id of the to-be-retrieved UsagePlanKey resource representing a plan customer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_usage_plan_key(usage_plan_id, key_id, request_options=request_options)
        )

    def get_usage_plan_keys(
        self,
        usage_plan_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsagePlanKeys:
        """Gets all the usage plan keys representing the API keys added to a specified usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved
                UsagePlanKey resource representing a plan customer.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            name: A query parameter specifying the name of the to-be-returned usage plan keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_usage_plan_keys(
                usage_plan_id, position=position, limit=limit, name=name, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> KeysWithRawResponse:
        return self._with_raw_response


class AsyncKeys:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncKeysWithRawResponse(client, server, auth)

    async def create_usage_plan_key(
        self,
        usage_plan_id: str,
        *,
        body: UsageplansKeysRequest | UsageplansKeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsagePlanKey:
        """Creates a usage plan key for adding an existing API key to a usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-created
                UsagePlanKey resource representing a plan customer.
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
            await self._with_raw_response.create_usage_plan_key(
                usage_plan_id, body=body, request_options=request_options
            ),
        )

    async def delete_usage_plan_key(
        self, usage_plan_id: str, key_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a usage plan key and remove the underlying API key from the associated usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-deleted
                UsagePlanKey resource representing a plan customer.
            key_id: The Id of the UsagePlanKey resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_usage_plan_key(usage_plan_id, key_id, request_options=request_options)
        )

    async def get_usage_plan_key(
        self, usage_plan_id: str, key_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsagePlanKey:
        """Gets a usage plan key of a given key identifier.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved
                UsagePlanKey resource representing a plan customer.
            key_id: The key Id of the to-be-retrieved UsagePlanKey resource representing a plan customer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_usage_plan_key(usage_plan_id, key_id, request_options=request_options)
        )

    async def get_usage_plan_keys(
        self,
        usage_plan_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsagePlanKeys:
        """Gets all the usage plan keys representing the API keys added to a specified usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved
                UsagePlanKey resource representing a plan customer.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            name: A query parameter specifying the name of the to-be-returned usage plan keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_usage_plan_keys(
                usage_plan_id, position=position, limit=limit, name=name, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncKeysWithRawResponse:
        return self._with_raw_response


class KeysWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_usage_plan_key(
        self,
        usage_plan_id: str,
        *,
        body: UsageplansKeysRequest | UsageplansKeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsagePlanKey, CreateUsagePlanKeyErrorBody]:
        """Creates a usage plan key for adding an existing API key to a usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-created
                UsagePlanKey resource representing a plan customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/usageplans/{usagePlanId}/keys"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageplansKeysRequest | UsageplansKeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UsagePlanKey],
            error_mapper=create_usage_plan_key_error_mapper,
            request_options=request_options,
        )

    def delete_usage_plan_key(
        self, usage_plan_id: str, key_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteUsagePlanKeyErrorBody]:
        """Deletes a usage plan key and remove the underlying API key from the associated usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-deleted
                UsagePlanKey resource representing a plan customer.
            key_id: The Id of the UsagePlanKey resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/usageplans/{usagePlanId}/keys/{keyId}"),
            path_params=[param[str]("usagePlanId", usage_plan_id), param[str]("keyId", key_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_usage_plan_key_error_mapper,
            request_options=request_options,
        )

    def get_usage_plan_key(
        self, usage_plan_id: str, key_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsagePlanKey, GetUsagePlanKeyErrorBody]:
        """Gets a usage plan key of a given key identifier.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved
                UsagePlanKey resource representing a plan customer.
            key_id: The key Id of the to-be-retrieved UsagePlanKey resource representing a plan customer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usageplans/{usagePlanId}/keys/{keyId}"),
            path_params=[param[str]("usagePlanId", usage_plan_id), param[str]("keyId", key_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UsagePlanKey],
            error_mapper=get_usage_plan_key_error_mapper,
            request_options=request_options,
        )

    def get_usage_plan_keys(
        self,
        usage_plan_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsagePlanKeys, GetUsagePlanKeysErrorBody]:
        """Gets all the usage plan keys representing the API keys added to a specified usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved
                UsagePlanKey resource representing a plan customer.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            name: A query parameter specifying the name of the to-be-returned usage plan keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usageplans/{usagePlanId}/keys"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            query_params=[
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[str | None]("name", name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UsagePlanKeys],
            error_mapper=get_usage_plan_keys_error_mapper,
            request_options=request_options,
        )


class AsyncKeysWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_usage_plan_key(
        self,
        usage_plan_id: str,
        *,
        body: UsageplansKeysRequest | UsageplansKeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsagePlanKey, CreateUsagePlanKeyErrorBody]:
        """Creates a usage plan key for adding an existing API key to a usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-created
                UsagePlanKey resource representing a plan customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/usageplans/{usagePlanId}/keys"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageplansKeysRequest | UsageplansKeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UsagePlanKey],
            error_mapper=create_usage_plan_key_error_mapper,
            request_options=request_options,
        )

    async def delete_usage_plan_key(
        self, usage_plan_id: str, key_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteUsagePlanKeyErrorBody]:
        """Deletes a usage plan key and remove the underlying API key from the associated usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-deleted
                UsagePlanKey resource representing a plan customer.
            key_id: The Id of the UsagePlanKey resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/usageplans/{usagePlanId}/keys/{keyId}"),
            path_params=[param[str]("usagePlanId", usage_plan_id), param[str]("keyId", key_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_usage_plan_key_error_mapper,
            request_options=request_options,
        )

    async def get_usage_plan_key(
        self, usage_plan_id: str, key_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsagePlanKey, GetUsagePlanKeyErrorBody]:
        """Gets a usage plan key of a given key identifier.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved
                UsagePlanKey resource representing a plan customer.
            key_id: The key Id of the to-be-retrieved UsagePlanKey resource representing a plan customer.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usageplans/{usagePlanId}/keys/{keyId}"),
            path_params=[param[str]("usagePlanId", usage_plan_id), param[str]("keyId", key_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UsagePlanKey],
            error_mapper=get_usage_plan_key_error_mapper,
            request_options=request_options,
        )

    async def get_usage_plan_keys(
        self,
        usage_plan_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsagePlanKeys, GetUsagePlanKeysErrorBody]:
        """Gets all the usage plan keys representing the API keys added to a specified usage plan.

        Args:
            usage_plan_id: The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved
                UsagePlanKey resource representing a plan customer.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            name: A query parameter specifying the name of the to-be-returned usage plan keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usageplans/{usagePlanId}/keys"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            query_params=[
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[str | None]("name", name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UsagePlanKeys],
            error_mapper=get_usage_plan_keys_error_mapper,
            request_options=request_options,
        )
