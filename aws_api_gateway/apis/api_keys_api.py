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
from ..errors.create_api_key_error import CreateApiKeyErrorBody, create_api_key_error_mapper
from ..errors.delete_api_key_error import DeleteApiKeyErrorBody, delete_api_key_error_mapper
from ..errors.get_api_key_error import GetApiKeyErrorBody, get_api_key_error_mapper
from ..errors.get_api_keys_error import GetApiKeysErrorBody, get_api_keys_error_mapper
from ..errors.import_api_keys_error import ImportApiKeysErrorBody, import_api_keys_error_mapper
from ..errors.update_api_key_error import UpdateApiKeyErrorBody, update_api_key_error_mapper
from ..models.api_key import ApiKey
from ..models.api_key_ids import ApiKeyIds
from ..models.api_keys import ApiKeys
from ..models.apikeys_request import ApikeysRequest, ApikeysRequestDict
from ..models.apikeys_request_update_api_key import ApikeysRequestUpdateApiKey, ApikeysRequestUpdateApiKeyDict
from ..models.enums.format import FormatOrStr
from ..server.server import Server


class ApiKeysApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApiKeysApiWithRawResponse(client, server, auth)

    def create_api_key(
        self,
        *,
        body: ApikeysRequest | ApikeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Create an ApiKey resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.create_api_key(body=body, request_options=request_options))

    def delete_api_key(self, api_key: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes the ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_api_key(api_key, request_options=request_options))

    def get_api_key(
        self, api_key: str, *, include_value: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiKey:
        """Gets information about the current ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource.
            include_value: A boolean flag to specify whether (true) or not (false) the result contains the key value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_api_key(api_key, include_value=include_value, request_options=request_options)
        )

    def get_api_keys(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        customer_id: str | None = None,
        include_values: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiKeys:
        """Gets information about the current ApiKeys resource.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            name: The name of queried API keys.
            customer_id: The identifier of a customer in Amazon Web Services Marketplace or an external system, such as
                a developer portal.
            include_values: A boolean flag to specify whether (true) or not (false) the result contains key values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_api_keys(
                position=position,
                limit=limit,
                name=name,
                customer_id=customer_id,
                include_values=include_values,
                request_options=request_options,
            ),
        )

    def import_api_keys(
        self,
        format_: FormatOrStr,
        *,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiKeyIds:
        """Import API keys from an external source, such as a CSV-formatted file.

        Args:
            format_: A query parameter to specify the input format to imported API keys. Currently, only the csv format
                is supported.
            failonwarnings: A query parameter to indicate whether to rollback ApiKey importation (true) or not (false)
                when error is encountered.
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
            self._with_raw_response.import_api_keys(
                format_, failonwarnings=failonwarnings, body=body, request_options=request_options
            ),
        )

    def update_api_key(
        self,
        api_key: str,
        *,
        body: ApikeysRequestUpdateApiKey | ApikeysRequestUpdateApiKeyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Changes information about an ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.update_api_key(api_key, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ApiKeysApiWithRawResponse:
        return self._with_raw_response


class AsyncApiKeysApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApiKeysApiWithRawResponse(client, server, auth)

    async def create_api_key(
        self,
        *,
        body: ApikeysRequest | ApikeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Create an ApiKey resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(await self._with_raw_response.create_api_key(body=body, request_options=request_options))

    async def delete_api_key(self, api_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes the ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.delete_api_key(api_key, request_options=request_options))

    async def get_api_key(
        self,
        api_key: str,
        *,
        include_value: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Gets information about the current ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource.
            include_value: A boolean flag to specify whether (true) or not (false) the result contains the key value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_key(
                api_key, include_value=include_value, request_options=request_options
            ),
        )

    async def get_api_keys(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        customer_id: str | None = None,
        include_values: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiKeys:
        """Gets information about the current ApiKeys resource.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            name: The name of queried API keys.
            customer_id: The identifier of a customer in Amazon Web Services Marketplace or an external system, such as
                a developer portal.
            include_values: A boolean flag to specify whether (true) or not (false) the result contains key values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_keys(
                position=position,
                limit=limit,
                name=name,
                customer_id=customer_id,
                include_values=include_values,
                request_options=request_options,
            ),
        )

    async def import_api_keys(
        self,
        format_: FormatOrStr,
        *,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiKeyIds:
        """Import API keys from an external source, such as a CSV-formatted file.

        Args:
            format_: A query parameter to specify the input format to imported API keys. Currently, only the csv format
                is supported.
            failonwarnings: A query parameter to indicate whether to rollback ApiKey importation (true) or not (false)
                when error is encountered.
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
            await self._with_raw_response.import_api_keys(
                format_, failonwarnings=failonwarnings, body=body, request_options=request_options
            ),
        )

    async def update_api_key(
        self,
        api_key: str,
        *,
        body: ApikeysRequestUpdateApiKey | ApikeysRequestUpdateApiKeyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiKey:
        """Changes information about an ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(await self._with_raw_response.update_api_key(api_key, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncApiKeysApiWithRawResponse:
        return self._with_raw_response


class ApiKeysApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_api_key(
        self,
        *,
        body: ApikeysRequest | ApikeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, CreateApiKeyErrorBody]:
        """Create an ApiKey resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apikeys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApikeysRequest | ApikeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ApiKey],
            error_mapper=create_api_key_error_mapper,
            request_options=request_options,
        )

    def delete_api_key(
        self, api_key: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteApiKeyErrorBody]:
        """Deletes the ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apikeys/{apiKey}"),
            path_params=[param[str]("apiKey", api_key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_api_key_error_mapper,
            request_options=request_options,
        )

    def get_api_key(
        self, api_key: str, *, include_value: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiKey, GetApiKeyErrorBody]:
        """Gets information about the current ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource.
            include_value: A boolean flag to specify whether (true) or not (false) the result contains the key value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apikeys/{apiKey}"),
            path_params=[param[str]("apiKey", api_key)],
            query_params=[param[bool | None]("includeValue", include_value)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ApiKey],
            error_mapper=get_api_key_error_mapper,
            request_options=request_options,
        )

    def get_api_keys(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        customer_id: str | None = None,
        include_values: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKeys, GetApiKeysErrorBody]:
        """Gets information about the current ApiKeys resource.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            name: The name of queried API keys.
            customer_id: The identifier of a customer in Amazon Web Services Marketplace or an external system, such as
                a developer portal.
            include_values: A boolean flag to specify whether (true) or not (false) the result contains key values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apikeys"),
            query_params=[
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[str | None]("name", name),
                param[str | None]("customerId", customer_id),
                param[bool | None]("includeValues", include_values),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ApiKeys],
            error_mapper=get_api_keys_error_mapper,
            request_options=request_options,
        )

    def import_api_keys(
        self,
        format_: FormatOrStr,
        *,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKeyIds, ImportApiKeysErrorBody]:
        """Import API keys from an external source, such as a CSV-formatted file.

        Args:
            format_: A query parameter to specify the input format to imported API keys. Currently, only the csv format
                is supported.
            failonwarnings: A query parameter to indicate whether to rollback ApiKey importation (true) or not (false)
                when error is encountered.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apikeys?mode=import"),
            query_params=[param[FormatOrStr]("format", format_), param[bool | None]("failonwarnings", failonwarnings)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ApiKeyIds],
            error_mapper=import_api_keys_error_mapper,
            request_options=request_options,
        )

    def update_api_key(
        self,
        api_key: str,
        *,
        body: ApikeysRequestUpdateApiKey | ApikeysRequestUpdateApiKeyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, UpdateApiKeyErrorBody]:
        """Changes information about an ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/apikeys/{apiKey}"),
            path_params=[param[str]("apiKey", api_key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApikeysRequestUpdateApiKey | ApikeysRequestUpdateApiKeyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ApiKey],
            error_mapper=update_api_key_error_mapper,
            request_options=request_options,
        )


class AsyncApiKeysApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_api_key(
        self,
        *,
        body: ApikeysRequest | ApikeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, CreateApiKeyErrorBody]:
        """Create an ApiKey resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apikeys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApikeysRequest | ApikeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ApiKey],
            error_mapper=create_api_key_error_mapper,
            request_options=request_options,
        )

    async def delete_api_key(
        self, api_key: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteApiKeyErrorBody]:
        """Deletes the ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/apikeys/{apiKey}"),
            path_params=[param[str]("apiKey", api_key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_api_key_error_mapper,
            request_options=request_options,
        )

    async def get_api_key(
        self,
        api_key: str,
        *,
        include_value: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, GetApiKeyErrorBody]:
        """Gets information about the current ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource.
            include_value: A boolean flag to specify whether (true) or not (false) the result contains the key value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apikeys/{apiKey}"),
            path_params=[param[str]("apiKey", api_key)],
            query_params=[param[bool | None]("includeValue", include_value)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ApiKey],
            error_mapper=get_api_key_error_mapper,
            request_options=request_options,
        )

    async def get_api_keys(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        customer_id: str | None = None,
        include_values: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKeys, GetApiKeysErrorBody]:
        """Gets information about the current ApiKeys resource.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            name: The name of queried API keys.
            customer_id: The identifier of a customer in Amazon Web Services Marketplace or an external system, such as
                a developer portal.
            include_values: A boolean flag to specify whether (true) or not (false) the result contains key values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/apikeys"),
            query_params=[
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[str | None]("name", name),
                param[str | None]("customerId", customer_id),
                param[bool | None]("includeValues", include_values),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ApiKeys],
            error_mapper=get_api_keys_error_mapper,
            request_options=request_options,
        )

    async def import_api_keys(
        self,
        format_: FormatOrStr,
        *,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKeyIds, ImportApiKeysErrorBody]:
        """Import API keys from an external source, such as a CSV-formatted file.

        Args:
            format_: A query parameter to specify the input format to imported API keys. Currently, only the csv format
                is supported.
            failonwarnings: A query parameter to indicate whether to rollback ApiKey importation (true) or not (false)
                when error is encountered.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/apikeys?mode=import"),
            query_params=[param[FormatOrStr]("format", format_), param[bool | None]("failonwarnings", failonwarnings)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ApiKeyIds],
            error_mapper=import_api_keys_error_mapper,
            request_options=request_options,
        )

    async def update_api_key(
        self,
        api_key: str,
        *,
        body: ApikeysRequestUpdateApiKey | ApikeysRequestUpdateApiKeyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiKey, UpdateApiKeyErrorBody]:
        """Changes information about an ApiKey resource.

        Args:
            api_key: The identifier of the ApiKey resource to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/apikeys/{apiKey}"),
            path_params=[param[str]("apiKey", api_key)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApikeysRequestUpdateApiKey | ApikeysRequestUpdateApiKeyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ApiKey],
            error_mapper=update_api_key_error_mapper,
            request_options=request_options,
        )
