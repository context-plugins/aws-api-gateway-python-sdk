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
from ..errors.create_deployment_amazon_api_gateway_deployments_api_error import (
    CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody,
    create_deployment_amazon_api_gateway_deployments_api_error_mapper,
)
from ..errors.create_deployment_error import CreateDeploymentErrorBody, create_deployment_error_mapper
from ..errors.delete_deployment_amazon_api_gateway_deployments_api_error import (
    DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody,
    delete_deployment_amazon_api_gateway_deployments_api_error_mapper,
)
from ..errors.delete_deployment_error import DeleteDeploymentErrorBody, delete_deployment_error_mapper
from ..errors.get_deployment_amazon_api_gateway_deployments_api_error import (
    GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody,
    get_deployment_amazon_api_gateway_deployments_api_error_mapper,
)
from ..errors.get_deployment_error import GetDeploymentErrorBody, get_deployment_error_mapper
from ..errors.get_deployments_amazon_api_gateway_deployments_api_error import (
    GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody,
    get_deployments_amazon_api_gateway_deployments_api_error_mapper,
)
from ..errors.get_deployments_error import GetDeploymentsErrorBody, get_deployments_error_mapper
from ..errors.update_deployment_amazon_api_gateway_deployments_api_error import (
    UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody,
    update_deployment_amazon_api_gateway_deployments_api_error_mapper,
)
from ..errors.update_deployment_error import UpdateDeploymentErrorBody, update_deployment_error_mapper
from ..models.create_deployment_response import CreateDeploymentResponse
from ..models.deployment import Deployment
from ..models.deployments import Deployments
from ..models.get_deployment_response import GetDeploymentResponse
from ..models.get_deployments_response import GetDeploymentsResponse
from ..models.restapis_deployments_request import RestapisDeploymentsRequest, RestapisDeploymentsRequestDict
from ..models.restapis_deployments_request_update_deployment import (
    RestapisDeploymentsRequestUpdateDeployment,
    RestapisDeploymentsRequestUpdateDeploymentDict,
)
from ..models.update_deployment_response import UpdateDeploymentResponse
from ..models.v2_apis_deployments_request import V2ApisDeploymentsRequest, V2ApisDeploymentsRequestDict
from ..models.v2_apis_deployments_request_update_deployment import (
    V2ApisDeploymentsRequestUpdateDeployment,
    V2ApisDeploymentsRequestUpdateDeploymentDict,
)
from ..server.server import Server


class DeploymentsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeploymentsApiWithRawResponse(client, server, auth)

    def create_deployment(
        self,
        rest_api_id: str,
        *,
        body: RestapisDeploymentsRequest | RestapisDeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Deployment:
        """Creates a Deployment resource, which makes a specified RestApi callable over the internet.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException ServiceUnavailableException UnauthorizedException ``error`` is ``BadRequestException |
                UnauthorizedException | NotFoundException | ConflictException | LimitExceededException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.create_deployment(rest_api_id, body=body, request_options=request_options)
        )

    def create_deployment_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        *,
        body: V2ApisDeploymentsRequest | V2ApisDeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDeploymentResponse:
        """Creates a Deployment for an API.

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
            self._with_raw_response.create_deployment_amazon_api_gateway_deployments_api(
                api_id, body=body, request_options=request_options
            ),
        )

    def delete_deployment(
        self, rest_api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Deployment resource. Deleting a deployment will only succeed if there are no Stage resources
        associated with it.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The identifier of the Deployment resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_deployment(rest_api_id, deployment_id, request_options=request_options)
        )

    def delete_deployment_amazon_api_gateway_deployments_api(
        self, api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_deployment_amazon_api_gateway_deployments_api(
                api_id, deployment_id, request_options=request_options
            ),
        )

    def get_deployment(
        self,
        rest_api_id: str,
        deployment_id: str,
        *,
        embed: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Deployment:
        """Gets information about a Deployment resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The identifier of the Deployment resource to get information about.
            embed: A query parameter to retrieve the specified embedded resources of the returned Deployment resource in
                the response. In a REST API call, this embed parameter value is a list of comma-separated strings, as in
                GET /restapis/{restapi_id}/deployments/{deployment_id}?embed=var1,var2. The SDK and other
                platform-dependent libraries might use a different format for the list. Currently, this request supports
                only retrieval of the embedded API summary this way. Hence, the parameter value must be a single-valued
                list containing only the "apisummary" string. For example, GET /restapis/{restapi_id}/deployme
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException ServiceUnavailableException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                TooManyRequestsException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_deployment(
                rest_api_id, deployment_id, embed=embed, request_options=request_options
            ),
        )

    def get_deployment_amazon_api_gateway_deployments_api(
        self, api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDeploymentResponse:
        """Gets a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_deployment_amazon_api_gateway_deployments_api(
                api_id, deployment_id, request_options=request_options
            ),
        )

    def get_deployments(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Deployments:
        """Gets information about a Deployments collection.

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
            ApiError: BadRequestException NotFoundException ServiceUnavailableException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                TooManyRequestsException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_deployments(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    def get_deployments_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDeploymentsResponse:
        """Gets the Deployments for an API.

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
            self._with_raw_response.get_deployments_amazon_api_gateway_deployments_api(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_deployment(
        self,
        rest_api_id: str,
        deployment_id: str,
        *,
        body: RestapisDeploymentsRequestUpdateDeployment | RestapisDeploymentsRequestUpdateDeploymentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Deployment:
        """Changes information about a Deployment resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The replacement identifier for the Deployment resource to change information about.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException ServiceUnavailableException UnauthorizedException ``error`` is ``BadRequestException |
                UnauthorizedException | NotFoundException | ConflictException | LimitExceededException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_deployment(
                rest_api_id, deployment_id, body=body, request_options=request_options
            ),
        )

    def update_deployment_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        deployment_id: str,
        *,
        body: V2ApisDeploymentsRequestUpdateDeployment | V2ApisDeploymentsRequestUpdateDeploymentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDeploymentResponse:
        """Updates a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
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
            self._with_raw_response.update_deployment_amazon_api_gateway_deployments_api(
                api_id, deployment_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DeploymentsApiWithRawResponse:
        return self._with_raw_response


class AsyncDeploymentsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeploymentsApiWithRawResponse(client, server, auth)

    async def create_deployment(
        self,
        rest_api_id: str,
        *,
        body: RestapisDeploymentsRequest | RestapisDeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Deployment:
        """Creates a Deployment resource, which makes a specified RestApi callable over the internet.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException ServiceUnavailableException UnauthorizedException ``error`` is ``BadRequestException |
                UnauthorizedException | NotFoundException | ConflictException | LimitExceededException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_deployment(rest_api_id, body=body, request_options=request_options)
        )

    async def create_deployment_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        *,
        body: V2ApisDeploymentsRequest | V2ApisDeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDeploymentResponse:
        """Creates a Deployment for an API.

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
            await self._with_raw_response.create_deployment_amazon_api_gateway_deployments_api(
                api_id, body=body, request_options=request_options
            ),
        )

    async def delete_deployment(
        self, rest_api_id: str, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Deployment resource. Deleting a deployment will only succeed if there are no Stage resources
        associated with it.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The identifier of the Deployment resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_deployment(rest_api_id, deployment_id, request_options=request_options)
        )

    async def delete_deployment_amazon_api_gateway_deployments_api(
        self, api_id: str, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_deployment_amazon_api_gateway_deployments_api(
                api_id, deployment_id, request_options=request_options
            ),
        )

    async def get_deployment(
        self,
        rest_api_id: str,
        deployment_id: str,
        *,
        embed: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Deployment:
        """Gets information about a Deployment resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The identifier of the Deployment resource to get information about.
            embed: A query parameter to retrieve the specified embedded resources of the returned Deployment resource in
                the response. In a REST API call, this embed parameter value is a list of comma-separated strings, as in
                GET /restapis/{restapi_id}/deployments/{deployment_id}?embed=var1,var2. The SDK and other
                platform-dependent libraries might use a different format for the list. Currently, this request supports
                only retrieval of the embedded API summary this way. Hence, the parameter value must be a single-valued
                list containing only the "apisummary" string. For example, GET /restapis/{restapi_id}/deployme
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException ServiceUnavailableException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                TooManyRequestsException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_deployment(
                rest_api_id, deployment_id, embed=embed, request_options=request_options
            ),
        )

    async def get_deployment_amazon_api_gateway_deployments_api(
        self, api_id: str, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDeploymentResponse:
        """Gets a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_deployment_amazon_api_gateway_deployments_api(
                api_id, deployment_id, request_options=request_options
            ),
        )

    async def get_deployments(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Deployments:
        """Gets information about a Deployments collection.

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
            ApiError: BadRequestException NotFoundException ServiceUnavailableException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                TooManyRequestsException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_deployments(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    async def get_deployments_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDeploymentsResponse:
        """Gets the Deployments for an API.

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
            await self._with_raw_response.get_deployments_amazon_api_gateway_deployments_api(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_deployment(
        self,
        rest_api_id: str,
        deployment_id: str,
        *,
        body: RestapisDeploymentsRequestUpdateDeployment | RestapisDeploymentsRequestUpdateDeploymentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Deployment:
        """Changes information about a Deployment resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The replacement identifier for the Deployment resource to change information about.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException ServiceUnavailableException UnauthorizedException ``error`` is ``BadRequestException |
                UnauthorizedException | NotFoundException | ConflictException | LimitExceededException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_deployment(
                rest_api_id, deployment_id, body=body, request_options=request_options
            ),
        )

    async def update_deployment_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        deployment_id: str,
        *,
        body: V2ApisDeploymentsRequestUpdateDeployment | V2ApisDeploymentsRequestUpdateDeploymentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDeploymentResponse:
        """Updates a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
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
            await self._with_raw_response.update_deployment_amazon_api_gateway_deployments_api(
                api_id, deployment_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDeploymentsApiWithRawResponse:
        return self._with_raw_response


class DeploymentsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_deployment(
        self,
        rest_api_id: str,
        *,
        body: RestapisDeploymentsRequest | RestapisDeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Deployment, CreateDeploymentErrorBody]:
        """Creates a Deployment resource, which makes a specified RestApi callable over the internet.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/deployments"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisDeploymentsRequest | RestapisDeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Deployment],
            error_mapper=create_deployment_error_mapper,
            request_options=request_options,
        )

    def create_deployment_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        *,
        body: V2ApisDeploymentsRequest | V2ApisDeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeploymentResponse, CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody]:
        """Creates a Deployment for an API.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/deployments"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisDeploymentsRequest | V2ApisDeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDeploymentResponse],
            error_mapper=create_deployment_amazon_api_gateway_deployments_api_error_mapper,
            request_options=request_options,
        )

    def delete_deployment(
        self, rest_api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDeploymentErrorBody]:
        """Deletes a Deployment resource. Deleting a deployment will only succeed if there are no Stage resources
        associated with it.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The identifier of the Deployment resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/deployments/{deploymentId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("deploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_deployment_error_mapper,
            request_options=request_options,
        )

    def delete_deployment_amazon_api_gateway_deployments_api(
        self, api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody]:
        """Deletes a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/deployments/{DeploymentId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("DeploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_deployment_amazon_api_gateway_deployments_api_error_mapper,
            request_options=request_options,
        )

    def get_deployment(
        self,
        rest_api_id: str,
        deployment_id: str,
        *,
        embed: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Deployment, GetDeploymentErrorBody]:
        """Gets information about a Deployment resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The identifier of the Deployment resource to get information about.
            embed: A query parameter to retrieve the specified embedded resources of the returned Deployment resource in
                the response. In a REST API call, this embed parameter value is a list of comma-separated strings, as in
                GET /restapis/{restapi_id}/deployments/{deployment_id}?embed=var1,var2. The SDK and other
                platform-dependent libraries might use a different format for the list. Currently, this request supports
                only retrieval of the embedded API summary this way. Hence, the parameter value must be a single-valued
                list containing only the "apisummary" string. For example, GET /restapis/{restapi_id}/deployme
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/deployments/{deploymentId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("deploymentId", deployment_id)],
            query_params=[param[list[str] | None]("embed", embed)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Deployment],
            error_mapper=get_deployment_error_mapper,
            request_options=request_options,
        )

    def get_deployment_amazon_api_gateway_deployments_api(
        self, api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeploymentResponse, GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody]:
        """Gets a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/deployments/{DeploymentId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("DeploymentId", deployment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDeploymentResponse],
            error_mapper=get_deployment_amazon_api_gateway_deployments_api_error_mapper,
            request_options=request_options,
        )

    def get_deployments(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Deployments, GetDeploymentsErrorBody]:
        """Gets information about a Deployments collection.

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
            url_template=self._server.default("/restapis/{restApiId}/deployments"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Deployments],
            error_mapper=get_deployments_error_mapper,
            request_options=request_options,
        )

    def get_deployments_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDeploymentsResponse, GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody]:
        """Gets the Deployments for an API.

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
            url_template=self._server.default("/v2/apis/{ApiId}/deployments"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDeploymentsResponse],
            error_mapper=get_deployments_amazon_api_gateway_deployments_api_error_mapper,
            request_options=request_options,
        )

    def update_deployment(
        self,
        rest_api_id: str,
        deployment_id: str,
        *,
        body: RestapisDeploymentsRequestUpdateDeployment | RestapisDeploymentsRequestUpdateDeploymentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Deployment, UpdateDeploymentErrorBody]:
        """Changes information about a Deployment resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The replacement identifier for the Deployment resource to change information about.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/deployments/{deploymentId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("deploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                RestapisDeploymentsRequestUpdateDeployment | RestapisDeploymentsRequestUpdateDeploymentDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Deployment],
            error_mapper=update_deployment_error_mapper,
            request_options=request_options,
        )

    def update_deployment_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        deployment_id: str,
        *,
        body: V2ApisDeploymentsRequestUpdateDeployment | V2ApisDeploymentsRequestUpdateDeploymentDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDeploymentResponse, UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody]:
        """Updates a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/deployments/{DeploymentId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("DeploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ApisDeploymentsRequestUpdateDeployment | V2ApisDeploymentsRequestUpdateDeploymentDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDeploymentResponse],
            error_mapper=update_deployment_amazon_api_gateway_deployments_api_error_mapper,
            request_options=request_options,
        )


class AsyncDeploymentsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_deployment(
        self,
        rest_api_id: str,
        *,
        body: RestapisDeploymentsRequest | RestapisDeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Deployment, CreateDeploymentErrorBody]:
        """Creates a Deployment resource, which makes a specified RestApi callable over the internet.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/deployments"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisDeploymentsRequest | RestapisDeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Deployment],
            error_mapper=create_deployment_error_mapper,
            request_options=request_options,
        )

    async def create_deployment_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        *,
        body: V2ApisDeploymentsRequest | V2ApisDeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeploymentResponse, CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody]:
        """Creates a Deployment for an API.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/deployments"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisDeploymentsRequest | V2ApisDeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDeploymentResponse],
            error_mapper=create_deployment_amazon_api_gateway_deployments_api_error_mapper,
            request_options=request_options,
        )

    async def delete_deployment(
        self, rest_api_id: str, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDeploymentErrorBody]:
        """Deletes a Deployment resource. Deleting a deployment will only succeed if there are no Stage resources
        associated with it.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The identifier of the Deployment resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/deployments/{deploymentId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("deploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_deployment_error_mapper,
            request_options=request_options,
        )

    async def delete_deployment_amazon_api_gateway_deployments_api(
        self, api_id: str, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody]:
        """Deletes a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/deployments/{DeploymentId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("DeploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_deployment_amazon_api_gateway_deployments_api_error_mapper,
            request_options=request_options,
        )

    async def get_deployment(
        self,
        rest_api_id: str,
        deployment_id: str,
        *,
        embed: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Deployment, GetDeploymentErrorBody]:
        """Gets information about a Deployment resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The identifier of the Deployment resource to get information about.
            embed: A query parameter to retrieve the specified embedded resources of the returned Deployment resource in
                the response. In a REST API call, this embed parameter value is a list of comma-separated strings, as in
                GET /restapis/{restapi_id}/deployments/{deployment_id}?embed=var1,var2. The SDK and other
                platform-dependent libraries might use a different format for the list. Currently, this request supports
                only retrieval of the embedded API summary this way. Hence, the parameter value must be a single-valued
                list containing only the "apisummary" string. For example, GET /restapis/{restapi_id}/deployme
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/deployments/{deploymentId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("deploymentId", deployment_id)],
            query_params=[param[list[str] | None]("embed", embed)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Deployment],
            error_mapper=get_deployment_error_mapper,
            request_options=request_options,
        )

    async def get_deployment_amazon_api_gateway_deployments_api(
        self, api_id: str, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeploymentResponse, GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody]:
        """Gets a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/deployments/{DeploymentId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("DeploymentId", deployment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDeploymentResponse],
            error_mapper=get_deployment_amazon_api_gateway_deployments_api_error_mapper,
            request_options=request_options,
        )

    async def get_deployments(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Deployments, GetDeploymentsErrorBody]:
        """Gets information about a Deployments collection.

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
            url_template=self._server.default("/restapis/{restApiId}/deployments"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Deployments],
            error_mapper=get_deployments_error_mapper,
            request_options=request_options,
        )

    async def get_deployments_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDeploymentsResponse, GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody]:
        """Gets the Deployments for an API.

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
            url_template=self._server.default("/v2/apis/{ApiId}/deployments"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDeploymentsResponse],
            error_mapper=get_deployments_amazon_api_gateway_deployments_api_error_mapper,
            request_options=request_options,
        )

    async def update_deployment(
        self,
        rest_api_id: str,
        deployment_id: str,
        *,
        body: RestapisDeploymentsRequestUpdateDeployment | RestapisDeploymentsRequestUpdateDeploymentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Deployment, UpdateDeploymentErrorBody]:
        """Changes information about a Deployment resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The replacement identifier for the Deployment resource to change information about.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/deployments/{deploymentId}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("deploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                RestapisDeploymentsRequestUpdateDeployment | RestapisDeploymentsRequestUpdateDeploymentDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Deployment],
            error_mapper=update_deployment_error_mapper,
            request_options=request_options,
        )

    async def update_deployment_amazon_api_gateway_deployments_api(
        self,
        api_id: str,
        deployment_id: str,
        *,
        body: V2ApisDeploymentsRequestUpdateDeployment | V2ApisDeploymentsRequestUpdateDeploymentDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDeploymentResponse, UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody]:
        """Updates a Deployment.

        Args:
            api_id: The API identifier.
            deployment_id: The deployment ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/deployments/{DeploymentId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("DeploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ApisDeploymentsRequestUpdateDeployment | V2ApisDeploymentsRequestUpdateDeploymentDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDeploymentResponse],
            error_mapper=update_deployment_amazon_api_gateway_deployments_api_error_mapper,
            request_options=request_options,
        )
