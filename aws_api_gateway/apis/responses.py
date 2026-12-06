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
from ..errors.delete_method_response_error import DeleteMethodResponseErrorBody, delete_method_response_error_mapper
from ..errors.get_method_response_error import GetMethodResponseErrorBody, get_method_response_error_mapper
from ..errors.put_method_response_error import PutMethodResponseErrorBody, put_method_response_error_mapper
from ..errors.update_method_response_error import UpdateMethodResponseErrorBody, update_method_response_error_mapper
from ..models.method_response import MethodResponse
from ..models.restapis_resources_methods_http_method_responses_status_code_request import (
    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest,
    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict,
)
from ..models.restapis_resources_methods_http_method_responses_status_code_request_update_method_response import (
    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse,
    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict,
)
from ..server.server import Server


class Responses:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResponsesWithRawResponse(client, server, auth)

    def delete_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an existing MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code identifier for the MethodResponse resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_method_response(
                rest_api_id, resource_id, http_method, status_code, request_options=request_options
            ),
        )

    def get_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MethodResponse:
        """Describes a MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code for the MethodResponse resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``UnauthorizedException | NotFoundException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_method_response(
                rest_api_id, resource_id, http_method, status_code, request_options=request_options
            ),
        )

    def put_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest
            | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MethodResponse:
        """Adds a MethodResponse to an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The method response's status code.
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
            self._with_raw_response.put_method_response(
                rest_api_id, resource_id, http_method, status_code, body=body, request_options=request_options
            ),
        )

    def update_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse
            | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MethodResponse:
        """Updates an existing MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code for the MethodResponse resource.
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
            self._with_raw_response.update_method_response(
                rest_api_id, resource_id, http_method, status_code, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ResponsesWithRawResponse:
        return self._with_raw_response


class AsyncResponses:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResponsesWithRawResponse(client, server, auth)

    async def delete_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an existing MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code identifier for the MethodResponse resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_method_response(
                rest_api_id, resource_id, http_method, status_code, request_options=request_options
            ),
        )

    async def get_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MethodResponse:
        """Describes a MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code for the MethodResponse resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``UnauthorizedException | NotFoundException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_method_response(
                rest_api_id, resource_id, http_method, status_code, request_options=request_options
            ),
        )

    async def put_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest
            | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MethodResponse:
        """Adds a MethodResponse to an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The method response's status code.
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
            await self._with_raw_response.put_method_response(
                rest_api_id, resource_id, http_method, status_code, body=body, request_options=request_options
            ),
        )

    async def update_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse
            | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MethodResponse:
        """Updates an existing MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code for the MethodResponse resource.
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
            await self._with_raw_response.update_method_response(
                rest_api_id, resource_id, http_method, status_code, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncResponsesWithRawResponse:
        return self._with_raw_response


class ResponsesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteMethodResponseErrorBody]:
        """Deletes an existing MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code identifier for the MethodResponse resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_method_response_error_mapper,
            request_options=request_options,
        )

    def get_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MethodResponse, GetMethodResponseErrorBody]:
        """Describes a MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code for the MethodResponse resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[MethodResponse],
            error_mapper=get_method_response_error_mapper,
            request_options=request_options,
        )

    def put_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest
            | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MethodResponse, PutMethodResponseErrorBody]:
        """Adds a MethodResponse to an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The method response's status code.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest
                    | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[MethodResponse],
            error_mapper=put_method_response_error_mapper,
            request_options=request_options,
        )

    def update_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse
            | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MethodResponse, UpdateMethodResponseErrorBody]:
        """Updates an existing MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code for the MethodResponse resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse
                    | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[MethodResponse],
            error_mapper=update_method_response_error_mapper,
            request_options=request_options,
        )


class AsyncResponsesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteMethodResponseErrorBody]:
        """Deletes an existing MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code identifier for the MethodResponse resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_method_response_error_mapper,
            request_options=request_options,
        )

    async def get_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MethodResponse, GetMethodResponseErrorBody]:
        """Describes a MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code for the MethodResponse resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[MethodResponse],
            error_mapper=get_method_response_error_mapper,
            request_options=request_options,
        )

    async def put_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest
            | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MethodResponse, PutMethodResponseErrorBody]:
        """Adds a MethodResponse to an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The method response's status code.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest
                    | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[MethodResponse],
            error_mapper=put_method_response_error_mapper,
            request_options=request_options,
        )

    async def update_method_response(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        status_code: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse
            | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MethodResponse, UpdateMethodResponseErrorBody]:
        """Updates an existing MethodResponse resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the MethodResponse resource.
            http_method: The HTTP verb of the Method resource.
            status_code: The status code for the MethodResponse resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default(
                "/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}"
            ),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
                param[str]("statusCode", status_code),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse
                    | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[MethodResponse],
            error_mapper=update_method_response_error_mapper,
            request_options=request_options,
        )
