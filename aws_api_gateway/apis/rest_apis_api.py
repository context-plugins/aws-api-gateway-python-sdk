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
from ..errors.create_rest_api_error import CreateRestApiErrorBody, create_rest_api_error_mapper
from ..errors.delete_rest_api_error import DeleteRestApiErrorBody, delete_rest_api_error_mapper
from ..errors.get_rest_api_error import GetRestApiErrorBody, get_rest_api_error_mapper
from ..errors.get_rest_apis_error import GetRestApisErrorBody, get_rest_apis_error_mapper
from ..errors.import_rest_api_error import ImportRestApiErrorBody, import_rest_api_error_mapper
from ..errors.put_rest_api_error import PutRestApiErrorBody, put_rest_api_error_mapper
from ..errors.update_rest_api_error import UpdateRestApiErrorBody, update_rest_api_error_mapper
from ..models.enums.mode import ModeOrStr
from ..models.rest_api import RestApi
from ..models.rest_apis import RestApis
from ..models.restapis_request import RestapisRequest, RestapisRequestDict
from ..models.restapis_request_update_rest_api import RestapisRequestUpdateRestApi, RestapisRequestUpdateRestApiDict
from ..server.server import Server


class RestApisApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RestApisApiWithRawResponse(client, server, auth)

    def create_rest_api(
        self,
        *,
        body: RestapisRequest | RestapisRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RestApi:
        """Creates a new RestApi resource.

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
        return unwrap(self._with_raw_response.create_rest_api(body=body, request_options=request_options))

    def delete_rest_api(self, rest_api_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes the specified API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_rest_api(rest_api_id, request_options=request_options))

    def get_rest_api(self, rest_api_id: str, *, request_options: RequestOptionsOrDict | None = None) -> RestApi:
        """Lists the RestApi resource in the collection.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.get_rest_api(rest_api_id, request_options=request_options))

    def get_rest_apis(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RestApis:
        """Lists the RestApis resources for your collection.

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
            self._with_raw_response.get_rest_apis(position=position, limit=limit, request_options=request_options)
        )

    def import_rest_api(
        self,
        *,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RestApi:
        """A feature of the API Gateway control service for creating a new API from an external API definition file.

        Args:
            failonwarnings: A query parameter to indicate whether to rollback the API creation (true) or not (false)
                when a warning is encountered. The default value is false.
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
            self._with_raw_response.import_rest_api(
                failonwarnings=failonwarnings, body=body, request_options=request_options
            ),
        )

    def put_rest_api(
        self,
        rest_api_id: str,
        *,
        mode: ModeOrStr | None = None,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RestApi:
        """A feature of the API Gateway control service for updating an existing API with an input of external API
        definitions. The update can take the form of merging the supplied definition into the existing API or
        overwriting the existing API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            mode: The mode query parameter to specify the update mode. Valid values are "merge" and "overwrite". By
                default, the update mode is "merge".
            failonwarnings: A query parameter to indicate whether to rollback the API update (true) or not (false) when
                a warning is encountered. The default value is false.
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
            self._with_raw_response.put_rest_api(
                rest_api_id, mode=mode, failonwarnings=failonwarnings, body=body, request_options=request_options
            ),
        )

    def update_rest_api(
        self,
        rest_api_id: str,
        *,
        body: RestapisRequestUpdateRestApi | RestapisRequestUpdateRestApiDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RestApi:
        """Changes information about the specified API.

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
        return unwrap(self._with_raw_response.update_rest_api(rest_api_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> RestApisApiWithRawResponse:
        return self._with_raw_response


class AsyncRestApisApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRestApisApiWithRawResponse(client, server, auth)

    async def create_rest_api(
        self,
        *,
        body: RestapisRequest | RestapisRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RestApi:
        """Creates a new RestApi resource.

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
        return unwrap(await self._with_raw_response.create_rest_api(body=body, request_options=request_options))

    async def delete_rest_api(
        self, rest_api_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the specified API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.delete_rest_api(rest_api_id, request_options=request_options))

    async def get_rest_api(
        self, rest_api_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RestApi:
        """Lists the RestApi resource in the collection.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_rest_api(rest_api_id, request_options=request_options))

    async def get_rest_apis(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RestApis:
        """Lists the RestApis resources for your collection.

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
            await self._with_raw_response.get_rest_apis(position=position, limit=limit, request_options=request_options)
        )

    async def import_rest_api(
        self,
        *,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RestApi:
        """A feature of the API Gateway control service for creating a new API from an external API definition file.

        Args:
            failonwarnings: A query parameter to indicate whether to rollback the API creation (true) or not (false)
                when a warning is encountered. The default value is false.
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
            await self._with_raw_response.import_rest_api(
                failonwarnings=failonwarnings, body=body, request_options=request_options
            ),
        )

    async def put_rest_api(
        self,
        rest_api_id: str,
        *,
        mode: ModeOrStr | None = None,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RestApi:
        """A feature of the API Gateway control service for updating an existing API with an input of external API
        definitions. The update can take the form of merging the supplied definition into the existing API or
        overwriting the existing API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            mode: The mode query parameter to specify the update mode. Valid values are "merge" and "overwrite". By
                default, the update mode is "merge".
            failonwarnings: A query parameter to indicate whether to rollback the API update (true) or not (false) when
                a warning is encountered. The default value is false.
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
            await self._with_raw_response.put_rest_api(
                rest_api_id, mode=mode, failonwarnings=failonwarnings, body=body, request_options=request_options
            ),
        )

    async def update_rest_api(
        self,
        rest_api_id: str,
        *,
        body: RestapisRequestUpdateRestApi | RestapisRequestUpdateRestApiDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RestApi:
        """Changes information about the specified API.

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
            await self._with_raw_response.update_rest_api(rest_api_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRestApisApiWithRawResponse:
        return self._with_raw_response


class RestApisApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_rest_api(
        self,
        *,
        body: RestapisRequest | RestapisRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RestApi, CreateRestApiErrorBody]:
        """Creates a new RestApi resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisRequest | RestapisRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RestApi],
            error_mapper=create_rest_api_error_mapper,
            request_options=request_options,
        )

    def delete_rest_api(
        self, rest_api_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRestApiErrorBody]:
        """Deletes the specified API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_rest_api_error_mapper,
            request_options=request_options,
        )

    def get_rest_api(
        self, rest_api_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RestApi, GetRestApiErrorBody]:
        """Lists the RestApi resource in the collection.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}"),
            path_params=[param[str]("restApiId", rest_api_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RestApi],
            error_mapper=get_rest_api_error_mapper,
            request_options=request_options,
        )

    def get_rest_apis(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RestApis, GetRestApisErrorBody]:
        """Lists the RestApis resources for your collection.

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
            url_template=self._server.default("/restapis"),
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RestApis],
            error_mapper=get_rest_apis_error_mapper,
            request_options=request_options,
        )

    def import_rest_api(
        self,
        *,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RestApi, ImportRestApiErrorBody]:
        """A feature of the API Gateway control service for creating a new API from an external API definition file.

        Args:
            failonwarnings: A query parameter to indicate whether to rollback the API creation (true) or not (false)
                when a warning is encountered. The default value is false.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis?mode=import"),
            query_params=[param[bool | None]("failonwarnings", failonwarnings)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RestApi],
            error_mapper=import_rest_api_error_mapper,
            request_options=request_options,
        )

    def put_rest_api(
        self,
        rest_api_id: str,
        *,
        mode: ModeOrStr | None = None,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RestApi, PutRestApiErrorBody]:
        """A feature of the API Gateway control service for updating an existing API with an input of external API
        definitions. The update can take the form of merging the supplied definition into the existing API or
        overwriting the existing API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            mode: The mode query parameter to specify the update mode. Valid values are "merge" and "overwrite". By
                default, the update mode is "merge".
            failonwarnings: A query parameter to indicate whether to rollback the API update (true) or not (false) when
                a warning is encountered. The default value is false.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/restapis/{restApiId}"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[ModeOrStr | None]("mode", mode), param[bool | None]("failonwarnings", failonwarnings)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RestApi],
            error_mapper=put_rest_api_error_mapper,
            request_options=request_options,
        )

    def update_rest_api(
        self,
        rest_api_id: str,
        *,
        body: RestapisRequestUpdateRestApi | RestapisRequestUpdateRestApiDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RestApi, UpdateRestApiErrorBody]:
        """Changes information about the specified API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisRequestUpdateRestApi | RestapisRequestUpdateRestApiDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RestApi],
            error_mapper=update_rest_api_error_mapper,
            request_options=request_options,
        )


class AsyncRestApisApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_rest_api(
        self,
        *,
        body: RestapisRequest | RestapisRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RestApi, CreateRestApiErrorBody]:
        """Creates a new RestApi resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisRequest | RestapisRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RestApi],
            error_mapper=create_rest_api_error_mapper,
            request_options=request_options,
        )

    async def delete_rest_api(
        self, rest_api_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRestApiErrorBody]:
        """Deletes the specified API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_rest_api_error_mapper,
            request_options=request_options,
        )

    async def get_rest_api(
        self, rest_api_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RestApi, GetRestApiErrorBody]:
        """Lists the RestApi resource in the collection.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}"),
            path_params=[param[str]("restApiId", rest_api_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RestApi],
            error_mapper=get_rest_api_error_mapper,
            request_options=request_options,
        )

    async def get_rest_apis(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RestApis, GetRestApisErrorBody]:
        """Lists the RestApis resources for your collection.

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
            url_template=self._server.default("/restapis"),
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RestApis],
            error_mapper=get_rest_apis_error_mapper,
            request_options=request_options,
        )

    async def import_rest_api(
        self,
        *,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RestApi, ImportRestApiErrorBody]:
        """A feature of the API Gateway control service for creating a new API from an external API definition file.

        Args:
            failonwarnings: A query parameter to indicate whether to rollback the API creation (true) or not (false)
                when a warning is encountered. The default value is false.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis?mode=import"),
            query_params=[param[bool | None]("failonwarnings", failonwarnings)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RestApi],
            error_mapper=import_rest_api_error_mapper,
            request_options=request_options,
        )

    async def put_rest_api(
        self,
        rest_api_id: str,
        *,
        mode: ModeOrStr | None = None,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RestApi, PutRestApiErrorBody]:
        """A feature of the API Gateway control service for updating an existing API with an input of external API
        definitions. The update can take the form of merging the supplied definition into the existing API or
        overwriting the existing API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            mode: The mode query parameter to specify the update mode. Valid values are "merge" and "overwrite". By
                default, the update mode is "merge".
            failonwarnings: A query parameter to indicate whether to rollback the API update (true) or not (false) when
                a warning is encountered. The default value is false.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/restapis/{restApiId}"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[ModeOrStr | None]("mode", mode), param[bool | None]("failonwarnings", failonwarnings)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RestApi],
            error_mapper=put_rest_api_error_mapper,
            request_options=request_options,
        )

    async def update_rest_api(
        self,
        rest_api_id: str,
        *,
        body: RestapisRequestUpdateRestApi | RestapisRequestUpdateRestApiDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RestApi, UpdateRestApiErrorBody]:
        """Changes information about the specified API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisRequestUpdateRestApi | RestapisRequestUpdateRestApiDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RestApi],
            error_mapper=update_rest_api_error_mapper,
            request_options=request_options,
        )
