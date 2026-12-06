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
from ..errors.create_request_validator_error import (
    CreateRequestValidatorErrorBody,
    create_request_validator_error_mapper,
)
from ..errors.delete_request_validator_error import (
    DeleteRequestValidatorErrorBody,
    delete_request_validator_error_mapper,
)
from ..errors.get_request_validator_error import GetRequestValidatorErrorBody, get_request_validator_error_mapper
from ..errors.get_request_validators_error import GetRequestValidatorsErrorBody, get_request_validators_error_mapper
from ..errors.update_request_validator_error import (
    UpdateRequestValidatorErrorBody,
    update_request_validator_error_mapper,
)
from ..models.request_validator import RequestValidator
from ..models.request_validators import RequestValidators
from ..models.restapis_requestvalidators_request import (
    RestapisRequestvalidatorsRequest,
    RestapisRequestvalidatorsRequestDict,
)
from ..models.restapis_requestvalidators_request_update_request_validator import (
    RestapisRequestvalidatorsRequestUpdateRequestValidator,
    RestapisRequestvalidatorsRequestUpdateRequestValidatorDict,
)
from ..server.server import Server


class RequestValidatorsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RequestValidatorsApiWithRawResponse(client, server, auth)

    def create_request_validator(
        self,
        rest_api_id: str,
        *,
        body: RestapisRequestvalidatorsRequest | RestapisRequestvalidatorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RequestValidator:
        """Creates a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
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
            self._with_raw_response.create_request_validator(rest_api_id, body=body, request_options=request_options)
        )

    def delete_request_validator(
        self, rest_api_id: str, request_validator_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of the RequestValidator to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_request_validator(
                rest_api_id, request_validator_id, request_options=request_options
            ),
        )

    def get_request_validator(
        self, rest_api_id: str, request_validator_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> RequestValidator:
        """Gets a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of the RequestValidator to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_request_validator(
                rest_api_id, request_validator_id, request_options=request_options
            ),
        )

    def get_request_validators(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RequestValidators:
        """Gets the RequestValidators collection of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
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
            self._with_raw_response.get_request_validators(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    def update_request_validator(
        self,
        rest_api_id: str,
        request_validator_id: str,
        *,
        body: (
            RestapisRequestvalidatorsRequestUpdateRequestValidator
            | RestapisRequestvalidatorsRequestUpdateRequestValidatorDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RequestValidator:
        """Updates a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of RequestValidator to be updated.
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
            self._with_raw_response.update_request_validator(
                rest_api_id, request_validator_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RequestValidatorsApiWithRawResponse:
        return self._with_raw_response


class AsyncRequestValidatorsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRequestValidatorsApiWithRawResponse(client, server, auth)

    async def create_request_validator(
        self,
        rest_api_id: str,
        *,
        body: RestapisRequestvalidatorsRequest | RestapisRequestvalidatorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RequestValidator:
        """Creates a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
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
            await self._with_raw_response.create_request_validator(
                rest_api_id, body=body, request_options=request_options
            ),
        )

    async def delete_request_validator(
        self, rest_api_id: str, request_validator_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of the RequestValidator to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_request_validator(
                rest_api_id, request_validator_id, request_options=request_options
            ),
        )

    async def get_request_validator(
        self, rest_api_id: str, request_validator_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RequestValidator:
        """Gets a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of the RequestValidator to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_request_validator(
                rest_api_id, request_validator_id, request_options=request_options
            ),
        )

    async def get_request_validators(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RequestValidators:
        """Gets the RequestValidators collection of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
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
            await self._with_raw_response.get_request_validators(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    async def update_request_validator(
        self,
        rest_api_id: str,
        request_validator_id: str,
        *,
        body: (
            RestapisRequestvalidatorsRequestUpdateRequestValidator
            | RestapisRequestvalidatorsRequestUpdateRequestValidatorDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RequestValidator:
        """Updates a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of RequestValidator to be updated.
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
            await self._with_raw_response.update_request_validator(
                rest_api_id, request_validator_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRequestValidatorsApiWithRawResponse:
        return self._with_raw_response


class RequestValidatorsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_request_validator(
        self,
        rest_api_id: str,
        *,
        body: RestapisRequestvalidatorsRequest | RestapisRequestvalidatorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RequestValidator, CreateRequestValidatorErrorBody]:
        """Creates a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/requestvalidators"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisRequestvalidatorsRequest | RestapisRequestvalidatorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RequestValidator],
            error_mapper=create_request_validator_error_mapper,
            request_options=request_options,
        )

    def delete_request_validator(
        self, rest_api_id: str, request_validator_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRequestValidatorErrorBody]:
        """Deletes a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of the RequestValidator to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/requestvalidators/{requestValidatorId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("requestValidatorId", request_validator_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_request_validator_error_mapper,
            request_options=request_options,
        )

    def get_request_validator(
        self, rest_api_id: str, request_validator_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RequestValidator, GetRequestValidatorErrorBody]:
        """Gets a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of the RequestValidator to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/requestvalidators/{requestValidatorId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("requestValidatorId", request_validator_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RequestValidator],
            error_mapper=get_request_validator_error_mapper,
            request_options=request_options,
        )

    def get_request_validators(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RequestValidators, GetRequestValidatorsErrorBody]:
        """Gets the RequestValidators collection of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/requestvalidators"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RequestValidators],
            error_mapper=get_request_validators_error_mapper,
            request_options=request_options,
        )

    def update_request_validator(
        self,
        rest_api_id: str,
        request_validator_id: str,
        *,
        body: (
            RestapisRequestvalidatorsRequestUpdateRequestValidator
            | RestapisRequestvalidatorsRequestUpdateRequestValidatorDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RequestValidator, UpdateRequestValidatorErrorBody]:
        """Updates a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of RequestValidator to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/requestvalidators/{requestValidatorId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("requestValidatorId", request_validator_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisRequestvalidatorsRequestUpdateRequestValidator
                    | RestapisRequestvalidatorsRequestUpdateRequestValidatorDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RequestValidator],
            error_mapper=update_request_validator_error_mapper,
            request_options=request_options,
        )


class AsyncRequestValidatorsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_request_validator(
        self,
        rest_api_id: str,
        *,
        body: RestapisRequestvalidatorsRequest | RestapisRequestvalidatorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RequestValidator, CreateRequestValidatorErrorBody]:
        """Creates a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/requestvalidators"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisRequestvalidatorsRequest | RestapisRequestvalidatorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RequestValidator],
            error_mapper=create_request_validator_error_mapper,
            request_options=request_options,
        )

    async def delete_request_validator(
        self, rest_api_id: str, request_validator_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRequestValidatorErrorBody]:
        """Deletes a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of the RequestValidator to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/requestvalidators/{requestValidatorId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("requestValidatorId", request_validator_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_request_validator_error_mapper,
            request_options=request_options,
        )

    async def get_request_validator(
        self, rest_api_id: str, request_validator_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RequestValidator, GetRequestValidatorErrorBody]:
        """Gets a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of the RequestValidator to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/requestvalidators/{requestValidatorId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("requestValidatorId", request_validator_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RequestValidator],
            error_mapper=get_request_validator_error_mapper,
            request_options=request_options,
        )

    async def get_request_validators(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RequestValidators, GetRequestValidatorsErrorBody]:
        """Gets the RequestValidators collection of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/requestvalidators"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RequestValidators],
            error_mapper=get_request_validators_error_mapper,
            request_options=request_options,
        )

    async def update_request_validator(
        self,
        rest_api_id: str,
        request_validator_id: str,
        *,
        body: (
            RestapisRequestvalidatorsRequestUpdateRequestValidator
            | RestapisRequestvalidatorsRequestUpdateRequestValidatorDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RequestValidator, UpdateRequestValidatorErrorBody]:
        """Updates a RequestValidator of a given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_validator_id: The identifier of RequestValidator to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/requestvalidators/{requestValidatorId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("requestValidatorId", request_validator_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisRequestvalidatorsRequestUpdateRequestValidator
                    | RestapisRequestvalidatorsRequestUpdateRequestValidatorDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RequestValidator],
            error_mapper=update_request_validator_error_mapper,
            request_options=request_options,
        )
