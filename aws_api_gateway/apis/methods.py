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
from ..errors.delete_method_error import DeleteMethodErrorBody, delete_method_error_mapper
from ..errors.get_method_error import GetMethodErrorBody, get_method_error_mapper
from ..errors.put_method_error import PutMethodErrorBody, put_method_error_mapper
from ..errors.test_invoke_method_error import TestInvokeMethodErrorBody, test_invoke_method_error_mapper
from ..errors.update_method_error import UpdateMethodErrorBody, update_method_error_mapper
from ..models.method import Method
from ..models.restapis_resources_methods_http_method_request import (
    RestapisResourcesMethodsHttpMethodRequest,
    RestapisResourcesMethodsHttpMethodRequestDict,
)
from ..models.restapis_resources_methods_http_method_request_test_invoke_method import (
    RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod,
    RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict,
)
from ..models.restapis_resources_methods_http_method_request_update_method import (
    RestapisResourcesMethodsHttpMethodRequestUpdateMethod,
    RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict,
)
from ..models.test_invoke_method_response import TestInvokeMethodResponse
from ..server.server import Server


class Methods:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MethodsWithRawResponse(client, server, auth)

    def delete_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``UnauthorizedException | NotFoundException | ConflictException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_method(
                rest_api_id, resource_id, http_method, request_options=request_options
            ),
        )

    def get_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Method:
        """Describe an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: Specifies the method request's HTTP method type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``UnauthorizedException | NotFoundException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_method(rest_api_id, resource_id, http_method, request_options=request_options)
        )

    def put_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: RestapisResourcesMethodsHttpMethodRequest | RestapisResourcesMethodsHttpMethodRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Method:
        """Add a method to an existing Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the new Method resource.
            http_method: Specifies the method request's HTTP method type.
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
            self._with_raw_response.put_method(
                rest_api_id, resource_id, http_method, body=body, request_options=request_options
            ),
        )

    def test_invoke_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod
            | RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TestInvokeMethodResponse:
        """Simulate the invocation of a Method in your RestApi with headers, parameters, and an incoming request body.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a test invoke method request's resource ID.
            http_method: Specifies a test invoke method request's HTTP method.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.test_invoke_method(
                rest_api_id, resource_id, http_method, body=body, request_options=request_options
            ),
        )

    def update_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodRequestUpdateMethod
            | RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Method:
        """Updates an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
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
            self._with_raw_response.update_method(
                rest_api_id, resource_id, http_method, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MethodsWithRawResponse:
        return self._with_raw_response


class AsyncMethods:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMethodsWithRawResponse(client, server, auth)

    async def delete_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``UnauthorizedException | NotFoundException | ConflictException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_method(
                rest_api_id, resource_id, http_method, request_options=request_options
            ),
        )

    async def get_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Method:
        """Describe an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: Specifies the method request's HTTP method type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``UnauthorizedException | NotFoundException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_method(
                rest_api_id, resource_id, http_method, request_options=request_options
            ),
        )

    async def put_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: RestapisResourcesMethodsHttpMethodRequest | RestapisResourcesMethodsHttpMethodRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Method:
        """Add a method to an existing Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the new Method resource.
            http_method: Specifies the method request's HTTP method type.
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
            await self._with_raw_response.put_method(
                rest_api_id, resource_id, http_method, body=body, request_options=request_options
            ),
        )

    async def test_invoke_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod
            | RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TestInvokeMethodResponse:
        """Simulate the invocation of a Method in your RestApi with headers, parameters, and an incoming request body.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a test invoke method request's resource ID.
            http_method: Specifies a test invoke method request's HTTP method.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.test_invoke_method(
                rest_api_id, resource_id, http_method, body=body, request_options=request_options
            ),
        )

    async def update_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodRequestUpdateMethod
            | RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Method:
        """Updates an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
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
            await self._with_raw_response.update_method(
                rest_api_id, resource_id, http_method, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMethodsWithRawResponse:
        return self._with_raw_response


class MethodsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteMethodErrorBody]:
        """Deletes an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_method_error_mapper,
            request_options=request_options,
        )

    def get_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Method, GetMethodErrorBody]:
        """Describe an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: Specifies the method request's HTTP method type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Method],
            error_mapper=get_method_error_mapper,
            request_options=request_options,
        )

    def put_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: RestapisResourcesMethodsHttpMethodRequest | RestapisResourcesMethodsHttpMethodRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Method, PutMethodErrorBody]:
        """Add a method to an existing Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the new Method resource.
            http_method: Specifies the method request's HTTP method type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                RestapisResourcesMethodsHttpMethodRequest | RestapisResourcesMethodsHttpMethodRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Method],
            error_mapper=put_method_error_mapper,
            request_options=request_options,
        )

    def test_invoke_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod
            | RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TestInvokeMethodResponse, TestInvokeMethodErrorBody]:
        """Simulate the invocation of a Method in your RestApi with headers, parameters, and an incoming request body.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a test invoke method request's resource ID.
            http_method: Specifies a test invoke method request's HTTP method.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod
                    | RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TestInvokeMethodResponse],
            error_mapper=test_invoke_method_error_mapper,
            request_options=request_options,
        )

    def update_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodRequestUpdateMethod
            | RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Method, UpdateMethodErrorBody]:
        """Updates an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodRequestUpdateMethod
                    | RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Method],
            error_mapper=update_method_error_mapper,
            request_options=request_options,
        )


class AsyncMethodsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteMethodErrorBody]:
        """Deletes an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_method_error_mapper,
            request_options=request_options,
        )

    async def get_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Method, GetMethodErrorBody]:
        """Describe an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: Specifies the method request's HTTP method type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Method],
            error_mapper=get_method_error_mapper,
            request_options=request_options,
        )

    async def put_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: RestapisResourcesMethodsHttpMethodRequest | RestapisResourcesMethodsHttpMethodRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Method, PutMethodErrorBody]:
        """Add a method to an existing Resource resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the new Method resource.
            http_method: Specifies the method request's HTTP method type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                RestapisResourcesMethodsHttpMethodRequest | RestapisResourcesMethodsHttpMethodRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Method],
            error_mapper=put_method_error_mapper,
            request_options=request_options,
        )

    async def test_invoke_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod
            | RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TestInvokeMethodResponse, TestInvokeMethodErrorBody]:
        """Simulate the invocation of a Method in your RestApi with headers, parameters, and an incoming request body.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: Specifies a test invoke method request's resource ID.
            http_method: Specifies a test invoke method request's HTTP method.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod
                    | RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TestInvokeMethodResponse],
            error_mapper=test_invoke_method_error_mapper,
            request_options=request_options,
        )

    async def update_method(
        self,
        rest_api_id: str,
        resource_id: str,
        http_method: str,
        *,
        body: (
            RestapisResourcesMethodsHttpMethodRequestUpdateMethod
            | RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Method, UpdateMethodErrorBody]:
        """Updates an existing Method resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            resource_id: The Resource identifier for the Method resource.
            http_method: The HTTP verb of the Method resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("resourceId", resource_id),
                param[str]("httpMethod", http_method),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisResourcesMethodsHttpMethodRequestUpdateMethod
                    | RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Method],
            error_mapper=update_method_error_mapper,
            request_options=request_options,
        )
