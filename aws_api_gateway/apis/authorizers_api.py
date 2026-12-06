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
from ..errors.create_authorizer_amazon_api_gateway_authorizers_api_error import (
    CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody,
    create_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
)
from ..errors.create_authorizer_error import CreateAuthorizerErrorBody, create_authorizer_error_mapper
from ..errors.delete_authorizer_amazon_api_gateway_authorizers_api_error import (
    DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody,
    delete_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
)
from ..errors.delete_authorizer_error import DeleteAuthorizerErrorBody, delete_authorizer_error_mapper
from ..errors.get_authorizer_amazon_api_gateway_authorizers_api_error import (
    GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody,
    get_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
)
from ..errors.get_authorizer_error import GetAuthorizerErrorBody, get_authorizer_error_mapper
from ..errors.get_authorizers_amazon_api_gateway_authorizers_api_error import (
    GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody,
    get_authorizers_amazon_api_gateway_authorizers_api_error_mapper,
)
from ..errors.get_authorizers_error import GetAuthorizersErrorBody, get_authorizers_error_mapper
from ..errors.test_invoke_authorizer_error import TestInvokeAuthorizerErrorBody, test_invoke_authorizer_error_mapper
from ..errors.update_authorizer_amazon_api_gateway_authorizers_api_error import (
    UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody,
    update_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
)
from ..errors.update_authorizer_error import UpdateAuthorizerErrorBody, update_authorizer_error_mapper
from ..models.authorizer import Authorizer
from ..models.authorizers import Authorizers
from ..models.create_authorizer_response import CreateAuthorizerResponse
from ..models.get_authorizer_response import GetAuthorizerResponse
from ..models.get_authorizers_response import GetAuthorizersResponse
from ..models.restapis_authorizers_request import RestapisAuthorizersRequest, RestapisAuthorizersRequestDict
from ..models.restapis_authorizers_request_test_invoke_authorizer import (
    RestapisAuthorizersRequestTestInvokeAuthorizer,
    RestapisAuthorizersRequestTestInvokeAuthorizerDict,
)
from ..models.restapis_authorizers_request_update_authorizer import (
    RestapisAuthorizersRequestUpdateAuthorizer,
    RestapisAuthorizersRequestUpdateAuthorizerDict,
)
from ..models.test_invoke_authorizer_response import TestInvokeAuthorizerResponse
from ..models.update_authorizer_response import UpdateAuthorizerResponse
from ..models.v2_apis_authorizers_request import V2ApisAuthorizersRequest, V2ApisAuthorizersRequestDict
from ..models.v2_apis_authorizers_request_update_authorizer import (
    V2ApisAuthorizersRequestUpdateAuthorizer,
    V2ApisAuthorizersRequestUpdateAuthorizerDict,
)
from ..server.server import Server


class AuthorizersApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AuthorizersApiWithRawResponse(client, server, auth)

    def create_authorizer(
        self,
        rest_api_id: str,
        *,
        body: RestapisAuthorizersRequest | RestapisAuthorizersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Authorizer:
        """Adds a new Authorizer resource to an existing RestApi resource.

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
            self._with_raw_response.create_authorizer(rest_api_id, body=body, request_options=request_options)
        )

    def create_authorizer_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        *,
        body: V2ApisAuthorizersRequest | V2ApisAuthorizersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAuthorizerResponse:
        """Creates an Authorizer for an API.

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
        return unwrap(
            self._with_raw_response.create_authorizer_amazon_api_gateway_authorizers_api(
                api_id, body=body, request_options=request_options
            ),
        )

    def delete_authorizer(
        self, rest_api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_authorizer(rest_api_id, authorizer_id, request_options=request_options)
        )

    def delete_authorizer_amazon_api_gateway_authorizers_api(
        self, api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_authorizer_amazon_api_gateway_authorizers_api(
                api_id, authorizer_id, request_options=request_options
            ),
        )

    def get_authorizer(
        self, rest_api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Authorizer:
        """Describe an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_authorizer(rest_api_id, authorizer_id, request_options=request_options)
        )

    def get_authorizer_amazon_api_gateway_authorizers_api(
        self, api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAuthorizerResponse:
        """Gets an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_authorizer_amazon_api_gateway_authorizers_api(
                api_id, authorizer_id, request_options=request_options
            ),
        )

    def get_authorizers(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Authorizers:
        """Describe an existing Authorizers resource.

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
            self._with_raw_response.get_authorizers(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    def get_authorizers_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAuthorizersResponse:
        """Gets the Authorizers for an API.

        Args:
            api_id: The API identifier.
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
            self._with_raw_response.get_authorizers_amazon_api_gateway_authorizers_api(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def test_invoke_authorizer(
        self,
        rest_api_id: str,
        authorizer_id: str,
        *,
        body: (
            RestapisAuthorizersRequestTestInvokeAuthorizer | RestapisAuthorizersRequestTestInvokeAuthorizerDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TestInvokeAuthorizerResponse:
        """Simulate the execution of an Authorizer in your RestApi with headers, parameters, and an incoming request
        body.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: Specifies a test invoke authorizer request's Authorizer ID.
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
            self._with_raw_response.test_invoke_authorizer(
                rest_api_id, authorizer_id, body=body, request_options=request_options
            ),
        )

    def update_authorizer(
        self,
        rest_api_id: str,
        authorizer_id: str,
        *,
        body: RestapisAuthorizersRequestUpdateAuthorizer | RestapisAuthorizersRequestUpdateAuthorizerDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Authorizer:
        """Updates an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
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
            self._with_raw_response.update_authorizer(
                rest_api_id, authorizer_id, body=body, request_options=request_options
            ),
        )

    def update_authorizer_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        authorizer_id: str,
        *,
        body: V2ApisAuthorizersRequestUpdateAuthorizer | V2ApisAuthorizersRequestUpdateAuthorizerDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAuthorizerResponse:
        """Updates an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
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
            self._with_raw_response.update_authorizer_amazon_api_gateway_authorizers_api(
                api_id, authorizer_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AuthorizersApiWithRawResponse:
        return self._with_raw_response


class AsyncAuthorizersApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAuthorizersApiWithRawResponse(client, server, auth)

    async def create_authorizer(
        self,
        rest_api_id: str,
        *,
        body: RestapisAuthorizersRequest | RestapisAuthorizersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Authorizer:
        """Adds a new Authorizer resource to an existing RestApi resource.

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
            await self._with_raw_response.create_authorizer(rest_api_id, body=body, request_options=request_options)
        )

    async def create_authorizer_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        *,
        body: V2ApisAuthorizersRequest | V2ApisAuthorizersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAuthorizerResponse:
        """Creates an Authorizer for an API.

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
        return unwrap(
            await self._with_raw_response.create_authorizer_amazon_api_gateway_authorizers_api(
                api_id, body=body, request_options=request_options
            ),
        )

    async def delete_authorizer(
        self, rest_api_id: str, authorizer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_authorizer(rest_api_id, authorizer_id, request_options=request_options)
        )

    async def delete_authorizer_amazon_api_gateway_authorizers_api(
        self, api_id: str, authorizer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_authorizer_amazon_api_gateway_authorizers_api(
                api_id, authorizer_id, request_options=request_options
            ),
        )

    async def get_authorizer(
        self, rest_api_id: str, authorizer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Authorizer:
        """Describe an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_authorizer(rest_api_id, authorizer_id, request_options=request_options)
        )

    async def get_authorizer_amazon_api_gateway_authorizers_api(
        self, api_id: str, authorizer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAuthorizerResponse:
        """Gets an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_authorizer_amazon_api_gateway_authorizers_api(
                api_id, authorizer_id, request_options=request_options
            ),
        )

    async def get_authorizers(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Authorizers:
        """Describe an existing Authorizers resource.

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
            await self._with_raw_response.get_authorizers(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    async def get_authorizers_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAuthorizersResponse:
        """Gets the Authorizers for an API.

        Args:
            api_id: The API identifier.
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
            await self._with_raw_response.get_authorizers_amazon_api_gateway_authorizers_api(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def test_invoke_authorizer(
        self,
        rest_api_id: str,
        authorizer_id: str,
        *,
        body: (
            RestapisAuthorizersRequestTestInvokeAuthorizer | RestapisAuthorizersRequestTestInvokeAuthorizerDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TestInvokeAuthorizerResponse:
        """Simulate the execution of an Authorizer in your RestApi with headers, parameters, and an incoming request
        body.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: Specifies a test invoke authorizer request's Authorizer ID.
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
            await self._with_raw_response.test_invoke_authorizer(
                rest_api_id, authorizer_id, body=body, request_options=request_options
            ),
        )

    async def update_authorizer(
        self,
        rest_api_id: str,
        authorizer_id: str,
        *,
        body: RestapisAuthorizersRequestUpdateAuthorizer | RestapisAuthorizersRequestUpdateAuthorizerDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Authorizer:
        """Updates an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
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
            await self._with_raw_response.update_authorizer(
                rest_api_id, authorizer_id, body=body, request_options=request_options
            ),
        )

    async def update_authorizer_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        authorizer_id: str,
        *,
        body: V2ApisAuthorizersRequestUpdateAuthorizer | V2ApisAuthorizersRequestUpdateAuthorizerDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAuthorizerResponse:
        """Updates an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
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
            await self._with_raw_response.update_authorizer_amazon_api_gateway_authorizers_api(
                api_id, authorizer_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAuthorizersApiWithRawResponse:
        return self._with_raw_response


class AuthorizersApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_authorizer(
        self,
        rest_api_id: str,
        *,
        body: RestapisAuthorizersRequest | RestapisAuthorizersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Authorizer, CreateAuthorizerErrorBody]:
        """Adds a new Authorizer resource to an existing RestApi resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/authorizers"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisAuthorizersRequest | RestapisAuthorizersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Authorizer],
            error_mapper=create_authorizer_error_mapper,
            request_options=request_options,
        )

    def create_authorizer_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        *,
        body: V2ApisAuthorizersRequest | V2ApisAuthorizersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAuthorizerResponse, CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]:
        """Creates an Authorizer for an API.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/authorizers"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisAuthorizersRequest | V2ApisAuthorizersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAuthorizerResponse],
            error_mapper=create_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
            request_options=request_options,
        )

    def delete_authorizer(
        self, rest_api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteAuthorizerErrorBody]:
        """Deletes an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/authorizers/{authorizerId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("authorizerId", authorizer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_authorizer_error_mapper,
            request_options=request_options,
        )

    def delete_authorizer_amazon_api_gateway_authorizers_api(
        self, api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]:
        """Deletes an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/authorizers/{AuthorizerId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("AuthorizerId", authorizer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
            request_options=request_options,
        )

    def get_authorizer(
        self, rest_api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Authorizer, GetAuthorizerErrorBody]:
        """Describe an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/authorizers/{authorizerId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("authorizerId", authorizer_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Authorizer],
            error_mapper=get_authorizer_error_mapper,
            request_options=request_options,
        )

    def get_authorizer_amazon_api_gateway_authorizers_api(
        self, api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAuthorizerResponse, GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]:
        """Gets an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/authorizers/{AuthorizerId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("AuthorizerId", authorizer_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAuthorizerResponse],
            error_mapper=get_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
            request_options=request_options,
        )

    def get_authorizers(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Authorizers, GetAuthorizersErrorBody]:
        """Describe an existing Authorizers resource.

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
            url_template=self._server.default("/restapis/{restApiId}/authorizers"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Authorizers],
            error_mapper=get_authorizers_error_mapper,
            request_options=request_options,
        )

    def get_authorizers_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAuthorizersResponse, GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody]:
        """Gets the Authorizers for an API.

        Args:
            api_id: The API identifier.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/authorizers"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAuthorizersResponse],
            error_mapper=get_authorizers_amazon_api_gateway_authorizers_api_error_mapper,
            request_options=request_options,
        )

    def test_invoke_authorizer(
        self,
        rest_api_id: str,
        authorizer_id: str,
        *,
        body: (
            RestapisAuthorizersRequestTestInvokeAuthorizer | RestapisAuthorizersRequestTestInvokeAuthorizerDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TestInvokeAuthorizerResponse, TestInvokeAuthorizerErrorBody]:
        """Simulate the execution of an Authorizer in your RestApi with headers, parameters, and an incoming request
        body.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: Specifies a test invoke authorizer request's Authorizer ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/authorizers/{authorizerId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("authorizerId", authorizer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisAuthorizersRequestTestInvokeAuthorizer
                    | RestapisAuthorizersRequestTestInvokeAuthorizerDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TestInvokeAuthorizerResponse],
            error_mapper=test_invoke_authorizer_error_mapper,
            request_options=request_options,
        )

    def update_authorizer(
        self,
        rest_api_id: str,
        authorizer_id: str,
        *,
        body: RestapisAuthorizersRequestUpdateAuthorizer | RestapisAuthorizersRequestUpdateAuthorizerDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Authorizer, UpdateAuthorizerErrorBody]:
        """Updates an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/authorizers/{authorizerId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("authorizerId", authorizer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                RestapisAuthorizersRequestUpdateAuthorizer | RestapisAuthorizersRequestUpdateAuthorizerDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Authorizer],
            error_mapper=update_authorizer_error_mapper,
            request_options=request_options,
        )

    def update_authorizer_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        authorizer_id: str,
        *,
        body: V2ApisAuthorizersRequestUpdateAuthorizer | V2ApisAuthorizersRequestUpdateAuthorizerDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAuthorizerResponse, UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]:
        """Updates an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/authorizers/{AuthorizerId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("AuthorizerId", authorizer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ApisAuthorizersRequestUpdateAuthorizer | V2ApisAuthorizersRequestUpdateAuthorizerDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAuthorizerResponse],
            error_mapper=update_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
            request_options=request_options,
        )


class AsyncAuthorizersApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_authorizer(
        self,
        rest_api_id: str,
        *,
        body: RestapisAuthorizersRequest | RestapisAuthorizersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Authorizer, CreateAuthorizerErrorBody]:
        """Adds a new Authorizer resource to an existing RestApi resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/authorizers"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisAuthorizersRequest | RestapisAuthorizersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Authorizer],
            error_mapper=create_authorizer_error_mapper,
            request_options=request_options,
        )

    async def create_authorizer_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        *,
        body: V2ApisAuthorizersRequest | V2ApisAuthorizersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAuthorizerResponse, CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]:
        """Creates an Authorizer for an API.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/authorizers"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisAuthorizersRequest | V2ApisAuthorizersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAuthorizerResponse],
            error_mapper=create_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
            request_options=request_options,
        )

    async def delete_authorizer(
        self, rest_api_id: str, authorizer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteAuthorizerErrorBody]:
        """Deletes an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/authorizers/{authorizerId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("authorizerId", authorizer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_authorizer_error_mapper,
            request_options=request_options,
        )

    async def delete_authorizer_amazon_api_gateway_authorizers_api(
        self, api_id: str, authorizer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]:
        """Deletes an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/authorizers/{AuthorizerId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("AuthorizerId", authorizer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
            request_options=request_options,
        )

    async def get_authorizer(
        self, rest_api_id: str, authorizer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Authorizer, GetAuthorizerErrorBody]:
        """Describe an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/authorizers/{authorizerId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("authorizerId", authorizer_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Authorizer],
            error_mapper=get_authorizer_error_mapper,
            request_options=request_options,
        )

    async def get_authorizer_amazon_api_gateway_authorizers_api(
        self, api_id: str, authorizer_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAuthorizerResponse, GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]:
        """Gets an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/authorizers/{AuthorizerId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("AuthorizerId", authorizer_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAuthorizerResponse],
            error_mapper=get_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
            request_options=request_options,
        )

    async def get_authorizers(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Authorizers, GetAuthorizersErrorBody]:
        """Describe an existing Authorizers resource.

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
            url_template=self._server.default("/restapis/{restApiId}/authorizers"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Authorizers],
            error_mapper=get_authorizers_error_mapper,
            request_options=request_options,
        )

    async def get_authorizers_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAuthorizersResponse, GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody]:
        """Gets the Authorizers for an API.

        Args:
            api_id: The API identifier.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/authorizers"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAuthorizersResponse],
            error_mapper=get_authorizers_amazon_api_gateway_authorizers_api_error_mapper,
            request_options=request_options,
        )

    async def test_invoke_authorizer(
        self,
        rest_api_id: str,
        authorizer_id: str,
        *,
        body: (
            RestapisAuthorizersRequestTestInvokeAuthorizer | RestapisAuthorizersRequestTestInvokeAuthorizerDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TestInvokeAuthorizerResponse, TestInvokeAuthorizerErrorBody]:
        """Simulate the execution of an Authorizer in your RestApi with headers, parameters, and an incoming request
        body.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: Specifies a test invoke authorizer request's Authorizer ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/authorizers/{authorizerId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("authorizerId", authorizer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisAuthorizersRequestTestInvokeAuthorizer
                    | RestapisAuthorizersRequestTestInvokeAuthorizerDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TestInvokeAuthorizerResponse],
            error_mapper=test_invoke_authorizer_error_mapper,
            request_options=request_options,
        )

    async def update_authorizer(
        self,
        rest_api_id: str,
        authorizer_id: str,
        *,
        body: RestapisAuthorizersRequestUpdateAuthorizer | RestapisAuthorizersRequestUpdateAuthorizerDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Authorizer, UpdateAuthorizerErrorBody]:
        """Updates an existing Authorizer resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            authorizer_id: The identifier of the Authorizer resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/authorizers/{authorizerId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("authorizerId", authorizer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                RestapisAuthorizersRequestUpdateAuthorizer | RestapisAuthorizersRequestUpdateAuthorizerDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Authorizer],
            error_mapper=update_authorizer_error_mapper,
            request_options=request_options,
        )

    async def update_authorizer_amazon_api_gateway_authorizers_api(
        self,
        api_id: str,
        authorizer_id: str,
        *,
        body: V2ApisAuthorizersRequestUpdateAuthorizer | V2ApisAuthorizersRequestUpdateAuthorizerDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAuthorizerResponse, UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]:
        """Updates an Authorizer.

        Args:
            api_id: The API identifier.
            authorizer_id: The authorizer identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/authorizers/{AuthorizerId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("AuthorizerId", authorizer_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ApisAuthorizersRequestUpdateAuthorizer | V2ApisAuthorizersRequestUpdateAuthorizerDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAuthorizerResponse],
            error_mapper=update_authorizer_amazon_api_gateway_authorizers_api_error_mapper,
            request_options=request_options,
        )
