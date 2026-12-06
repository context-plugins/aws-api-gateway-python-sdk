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
from ..errors.create_api_error import CreateApiErrorBody, create_api_error_mapper
from ..errors.delete_api_error import DeleteApiErrorBody, delete_api_error_mapper
from ..errors.get_api_error import GetApiErrorBody, get_api_error_mapper
from ..errors.get_apis_error import GetApisErrorBody, get_apis_error_mapper
from ..errors.import_api_error import ImportApiErrorBody, import_api_error_mapper
from ..errors.reimport_api_error import ReimportApiErrorBody, reimport_api_error_mapper
from ..errors.update_api_error import UpdateApiErrorBody, update_api_error_mapper
from ..models.create_api_response import CreateApiResponse
from ..models.get_api_response import GetApiResponse
from ..models.get_apis_response import GetApisResponse
from ..models.import_api_response import ImportApiResponse
from ..models.reimport_api_response import ReimportApiResponse
from ..models.update_api_response import UpdateApiResponse
from ..models.v2_apis_request import V2ApisRequest, V2ApisRequestDict
from ..models.v2_apis_request_update_api import V2ApisRequestUpdateApi, V2ApisRequestUpdateApiDict
from ..models.v2_apis_request_with_body import V2ApisRequestWithBody, V2ApisRequestWithBodyDict
from ..server.server import Server


class ApisApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApisApiWithRawResponse(client, server, auth)

    def create_api(
        self,
        *,
        body: V2ApisRequest | V2ApisRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateApiResponse:
        """Creates an Api resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.create_api(body=body, request_options=request_options))

    def delete_api(self, api_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes an Api resource.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_api(api_id, request_options=request_options))

    def get_api(self, api_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetApiResponse:
        """Gets an Api resource.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.get_api(api_id, request_options=request_options))

    def get_apis(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetApisResponse:
        """Gets a collection of Api resources.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_apis(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def import_api(
        self,
        *,
        basepath: str | None = None,
        fail_on_warnings: bool | None = None,
        body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ImportApiResponse:
        """Imports an API.

        Args:
            basepath: Specifies how to interpret the base path of the API during import. Valid values are ignore,
                prepend, and split. The default value is ignore. To learn more, see Set the OpenAPI basePath Property.
                Supported only for HTTP APIs.
            fail_on_warnings: Specifies whether to rollback the API creation when a warning is encountered. By default,
                API creation continues if a warning is encountered.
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
            self._with_raw_response.import_api(
                basepath=basepath, fail_on_warnings=fail_on_warnings, body=body, request_options=request_options
            ),
        )

    def reimport_api(
        self,
        api_id: str,
        *,
        basepath: str | None = None,
        fail_on_warnings: bool | None = None,
        body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReimportApiResponse:
        """Puts an Api resource.

        Args:
            api_id: The API identifier.
            basepath: Specifies how to interpret the base path of the API during import. Valid values are ignore,
                prepend, and split. The default value is ignore. To learn more, see Set the OpenAPI basePath Property.
                Supported only for HTTP APIs.
            fail_on_warnings: Specifies whether to rollback the API creation when a warning is encountered. By default,
                API creation continues if a warning is encountered.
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
            self._with_raw_response.reimport_api(
                api_id, basepath=basepath, fail_on_warnings=fail_on_warnings, body=body, request_options=request_options
            ),
        )

    def update_api(
        self,
        api_id: str,
        *,
        body: V2ApisRequestUpdateApi | V2ApisRequestUpdateApiDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateApiResponse:
        """Updates an Api resource.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.update_api(api_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ApisApiWithRawResponse:
        return self._with_raw_response


class AsyncApisApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApisApiWithRawResponse(client, server, auth)

    async def create_api(
        self,
        *,
        body: V2ApisRequest | V2ApisRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateApiResponse:
        """Creates an Api resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.create_api(body=body, request_options=request_options))

    async def delete_api(self, api_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes an Api resource.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.delete_api(api_id, request_options=request_options))

    async def get_api(self, api_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> GetApiResponse:
        """Gets an Api resource.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.get_api(api_id, request_options=request_options))

    async def get_apis(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetApisResponse:
        """Gets a collection of Api resources.

        Args:
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_apis(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def import_api(
        self,
        *,
        basepath: str | None = None,
        fail_on_warnings: bool | None = None,
        body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ImportApiResponse:
        """Imports an API.

        Args:
            basepath: Specifies how to interpret the base path of the API during import. Valid values are ignore,
                prepend, and split. The default value is ignore. To learn more, see Set the OpenAPI basePath Property.
                Supported only for HTTP APIs.
            fail_on_warnings: Specifies whether to rollback the API creation when a warning is encountered. By default,
                API creation continues if a warning is encountered.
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
            await self._with_raw_response.import_api(
                basepath=basepath, fail_on_warnings=fail_on_warnings, body=body, request_options=request_options
            ),
        )

    async def reimport_api(
        self,
        api_id: str,
        *,
        basepath: str | None = None,
        fail_on_warnings: bool | None = None,
        body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReimportApiResponse:
        """Puts an Api resource.

        Args:
            api_id: The API identifier.
            basepath: Specifies how to interpret the base path of the API during import. Valid values are ignore,
                prepend, and split. The default value is ignore. To learn more, see Set the OpenAPI basePath Property.
                Supported only for HTTP APIs.
            fail_on_warnings: Specifies whether to rollback the API creation when a warning is encountered. By default,
                API creation continues if a warning is encountered.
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
            await self._with_raw_response.reimport_api(
                api_id, basepath=basepath, fail_on_warnings=fail_on_warnings, body=body, request_options=request_options
            ),
        )

    async def update_api(
        self,
        api_id: str,
        *,
        body: V2ApisRequestUpdateApi | V2ApisRequestUpdateApiDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateApiResponse:
        """Updates an Api resource.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayConflictException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.update_api(api_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncApisApiWithRawResponse:
        return self._with_raw_response


class ApisApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_api(
        self,
        *,
        body: V2ApisRequest | V2ApisRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApiResponse, CreateApiErrorBody]:
        """Creates an Api resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRequest | V2ApisRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateApiResponse],
            error_mapper=create_api_error_mapper,
            request_options=request_options,
        )

    def delete_api(
        self, api_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteApiErrorBody]:
        """Deletes an Api resource.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_api_error_mapper,
            request_options=request_options,
        )

    def get_api(
        self, api_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetApiResponse, GetApiErrorBody]:
        """Gets an Api resource.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}"),
            path_params=[param[str]("ApiId", api_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApiResponse],
            error_mapper=get_api_error_mapper,
            request_options=request_options,
        )

    def get_apis(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetApisResponse, GetApisErrorBody]:
        """Gets a collection of Api resources.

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
            url_template=self._server.default("/v2/apis"),
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApisResponse],
            error_mapper=get_apis_error_mapper,
            request_options=request_options,
        )

    def import_api(
        self,
        *,
        basepath: str | None = None,
        fail_on_warnings: bool | None = None,
        body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportApiResponse, ImportApiErrorBody]:
        """Imports an API.

        Args:
            basepath: Specifies how to interpret the base path of the API during import. Valid values are ignore,
                prepend, and split. The default value is ignore. To learn more, see Set the OpenAPI basePath Property.
                Supported only for HTTP APIs.
            fail_on_warnings: Specifies whether to rollback the API creation when a warning is encountered. By default,
                API creation continues if a warning is encountered.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/apis"),
            query_params=[
                param[str | None]("basepath", basepath),
                param[bool | None]("failOnWarnings", fail_on_warnings),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ImportApiResponse],
            error_mapper=import_api_error_mapper,
            request_options=request_options,
        )

    def reimport_api(
        self,
        api_id: str,
        *,
        basepath: str | None = None,
        fail_on_warnings: bool | None = None,
        body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReimportApiResponse, ReimportApiErrorBody]:
        """Puts an Api resource.

        Args:
            api_id: The API identifier.
            basepath: Specifies how to interpret the base path of the API during import. Valid values are ignore,
                prepend, and split. The default value is ignore. To learn more, see Set the OpenAPI basePath Property.
                Supported only for HTTP APIs.
            fail_on_warnings: Specifies whether to rollback the API creation when a warning is encountered. By default,
                API creation continues if a warning is encountered.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/apis/{ApiId}"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[
                param[str | None]("basepath", basepath),
                param[bool | None]("failOnWarnings", fail_on_warnings),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ReimportApiResponse],
            error_mapper=reimport_api_error_mapper,
            request_options=request_options,
        )

    def update_api(
        self,
        api_id: str,
        *,
        body: V2ApisRequestUpdateApi | V2ApisRequestUpdateApiDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApiResponse, UpdateApiErrorBody]:
        """Updates an Api resource.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRequestUpdateApi | V2ApisRequestUpdateApiDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateApiResponse],
            error_mapper=update_api_error_mapper,
            request_options=request_options,
        )


class AsyncApisApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_api(
        self,
        *,
        body: V2ApisRequest | V2ApisRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApiResponse, CreateApiErrorBody]:
        """Creates an Api resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRequest | V2ApisRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateApiResponse],
            error_mapper=create_api_error_mapper,
            request_options=request_options,
        )

    async def delete_api(
        self, api_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteApiErrorBody]:
        """Deletes an Api resource.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_api_error_mapper,
            request_options=request_options,
        )

    async def get_api(
        self, api_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetApiResponse, GetApiErrorBody]:
        """Gets an Api resource.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}"),
            path_params=[param[str]("ApiId", api_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApiResponse],
            error_mapper=get_api_error_mapper,
            request_options=request_options,
        )

    async def get_apis(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetApisResponse, GetApisErrorBody]:
        """Gets a collection of Api resources.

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
            url_template=self._server.default("/v2/apis"),
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApisResponse],
            error_mapper=get_apis_error_mapper,
            request_options=request_options,
        )

    async def import_api(
        self,
        *,
        basepath: str | None = None,
        fail_on_warnings: bool | None = None,
        body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportApiResponse, ImportApiErrorBody]:
        """Imports an API.

        Args:
            basepath: Specifies how to interpret the base path of the API during import. Valid values are ignore,
                prepend, and split. The default value is ignore. To learn more, see Set the OpenAPI basePath Property.
                Supported only for HTTP APIs.
            fail_on_warnings: Specifies whether to rollback the API creation when a warning is encountered. By default,
                API creation continues if a warning is encountered.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/apis"),
            query_params=[
                param[str | None]("basepath", basepath),
                param[bool | None]("failOnWarnings", fail_on_warnings),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ImportApiResponse],
            error_mapper=import_api_error_mapper,
            request_options=request_options,
        )

    async def reimport_api(
        self,
        api_id: str,
        *,
        basepath: str | None = None,
        fail_on_warnings: bool | None = None,
        body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReimportApiResponse, ReimportApiErrorBody]:
        """Puts an Api resource.

        Args:
            api_id: The API identifier.
            basepath: Specifies how to interpret the base path of the API during import. Valid values are ignore,
                prepend, and split. The default value is ignore. To learn more, see Set the OpenAPI basePath Property.
                Supported only for HTTP APIs.
            fail_on_warnings: Specifies whether to rollback the API creation when a warning is encountered. By default,
                API creation continues if a warning is encountered.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/apis/{ApiId}"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[
                param[str | None]("basepath", basepath),
                param[bool | None]("failOnWarnings", fail_on_warnings),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ReimportApiResponse],
            error_mapper=reimport_api_error_mapper,
            request_options=request_options,
        )

    async def update_api(
        self,
        api_id: str,
        *,
        body: V2ApisRequestUpdateApi | V2ApisRequestUpdateApiDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApiResponse, UpdateApiErrorBody]:
        """Updates an Api resource.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisRequestUpdateApi | V2ApisRequestUpdateApiDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateApiResponse],
            error_mapper=update_api_error_mapper,
            request_options=request_options,
        )
