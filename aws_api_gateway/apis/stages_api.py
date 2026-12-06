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
from ..errors.create_stage_amazon_api_gateway_stages_api_error import (
    CreateStageAmazonApiGatewayStagesApiErrorBody,
    create_stage_amazon_api_gateway_stages_api_error_mapper,
)
from ..errors.create_stage_error import CreateStageErrorBody, create_stage_error_mapper
from ..errors.delete_stage_amazon_api_gateway_stages_api_error import (
    DeleteStageAmazonApiGatewayStagesApiErrorBody,
    delete_stage_amazon_api_gateway_stages_api_error_mapper,
)
from ..errors.delete_stage_error import DeleteStageErrorBody, delete_stage_error_mapper
from ..errors.get_stage_amazon_api_gateway_stages_api_error import (
    GetStageAmazonApiGatewayStagesApiErrorBody,
    get_stage_amazon_api_gateway_stages_api_error_mapper,
)
from ..errors.get_stage_error import GetStageErrorBody, get_stage_error_mapper
from ..errors.get_stages_amazon_api_gateway_stages_api_error import (
    GetStagesAmazonApiGatewayStagesApiErrorBody,
    get_stages_amazon_api_gateway_stages_api_error_mapper,
)
from ..errors.get_stages_error import GetStagesErrorBody, get_stages_error_mapper
from ..errors.update_stage_amazon_api_gateway_stages_api_error import (
    UpdateStageAmazonApiGatewayStagesApiErrorBody,
    update_stage_amazon_api_gateway_stages_api_error_mapper,
)
from ..errors.update_stage_error import UpdateStageErrorBody, update_stage_error_mapper
from ..models.create_stage_response import CreateStageResponse
from ..models.get_stage_response import GetStageResponse
from ..models.get_stages_response import GetStagesResponse
from ..models.restapis_stages_request import RestapisStagesRequest, RestapisStagesRequestDict
from ..models.restapis_stages_request_update_stage import (
    RestapisStagesRequestUpdateStage,
    RestapisStagesRequestUpdateStageDict,
)
from ..models.stage import Stage
from ..models.stages import Stages
from ..models.update_stage_response import UpdateStageResponse
from ..models.v2_apis_stages_request import V2ApisStagesRequest, V2ApisStagesRequestDict
from ..models.v2_apis_stages_request_update_stage import (
    V2ApisStagesRequestUpdateStage,
    V2ApisStagesRequestUpdateStageDict,
)
from ..server.server import Server


class StagesApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StagesApiWithRawResponse(client, server, auth)

    def create_stage(
        self,
        rest_api_id: str,
        *,
        body: RestapisStagesRequest | RestapisStagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Stage:
        """Creates a new Stage resource that references a pre-existing Deployment for the API.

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
        return unwrap(self._with_raw_response.create_stage(rest_api_id, body=body, request_options=request_options))

    def create_stage_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        *,
        body: V2ApisStagesRequest | V2ApisStagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStageResponse:
        """Creates a Stage for an API.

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
            self._with_raw_response.create_stage_amazon_api_gateway_stages_api(
                api_id, body=body, request_options=request_options
            ),
        )

    def delete_stage(
        self, rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.delete_stage(rest_api_id, stage_name, request_options=request_options))

    def delete_stage_amazon_api_gateway_stages_api(
        self, api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_stage_amazon_api_gateway_stages_api(
                api_id, stage_name, request_options=request_options
            ),
        )

    def get_stage(
        self, rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Stage:
        """Gets information about a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.get_stage(rest_api_id, stage_name, request_options=request_options))

    def get_stage_amazon_api_gateway_stages_api(
        self, api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetStageResponse:
        """Gets a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_stage_amazon_api_gateway_stages_api(
                api_id, stage_name, request_options=request_options
            ),
        )

    def get_stages(
        self, rest_api_id: str, *, deployment_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Stages:
        """Gets information about one or more Stage resources.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The stages' deployment identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.get_stages(
                rest_api_id, deployment_id=deployment_id, request_options=request_options
            ),
        )

    def get_stages_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStagesResponse:
        """Gets the Stages for an API.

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
            self._with_raw_response.get_stages_amazon_api_gateway_stages_api(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_stage(
        self,
        rest_api_id: str,
        stage_name: str,
        *,
        body: RestapisStagesRequestUpdateStage | RestapisStagesRequestUpdateStageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Stage:
        """Changes information about a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to change information about.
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
            self._with_raw_response.update_stage(rest_api_id, stage_name, body=body, request_options=request_options)
        )

    def update_stage_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        stage_name: str,
        *,
        body: V2ApisStagesRequestUpdateStage | V2ApisStagesRequestUpdateStageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateStageResponse:
        """Updates a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores,
                or be $default. Maximum length is 128 characters.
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
            self._with_raw_response.update_stage_amazon_api_gateway_stages_api(
                api_id, stage_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> StagesApiWithRawResponse:
        return self._with_raw_response


class AsyncStagesApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStagesApiWithRawResponse(client, server, auth)

    async def create_stage(
        self,
        rest_api_id: str,
        *,
        body: RestapisStagesRequest | RestapisStagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Stage:
        """Creates a new Stage resource that references a pre-existing Deployment for the API.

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
            await self._with_raw_response.create_stage(rest_api_id, body=body, request_options=request_options)
        )

    async def create_stage_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        *,
        body: V2ApisStagesRequest | V2ApisStagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStageResponse:
        """Creates a Stage for an API.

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
            await self._with_raw_response.create_stage_amazon_api_gateway_stages_api(
                api_id, body=body, request_options=request_options
            ),
        )

    async def delete_stage(
        self, rest_api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_stage(rest_api_id, stage_name, request_options=request_options)
        )

    async def delete_stage_amazon_api_gateway_stages_api(
        self, api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_stage_amazon_api_gateway_stages_api(
                api_id, stage_name, request_options=request_options
            ),
        )

    async def get_stage(
        self, rest_api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Stage:
        """Gets information about a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(await self._with_raw_response.get_stage(rest_api_id, stage_name, request_options=request_options))

    async def get_stage_amazon_api_gateway_stages_api(
        self, api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetStageResponse:
        """Gets a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_stage_amazon_api_gateway_stages_api(
                api_id, stage_name, request_options=request_options
            ),
        )

    async def get_stages(
        self,
        rest_api_id: str,
        *,
        deployment_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Stages:
        """Gets information about one or more Stage resources.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The stages' deployment identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_stages(
                rest_api_id, deployment_id=deployment_id, request_options=request_options
            ),
        )

    async def get_stages_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStagesResponse:
        """Gets the Stages for an API.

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
            await self._with_raw_response.get_stages_amazon_api_gateway_stages_api(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_stage(
        self,
        rest_api_id: str,
        stage_name: str,
        *,
        body: RestapisStagesRequestUpdateStage | RestapisStagesRequestUpdateStageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Stage:
        """Changes information about a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to change information about.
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
            await self._with_raw_response.update_stage(
                rest_api_id, stage_name, body=body, request_options=request_options
            ),
        )

    async def update_stage_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        stage_name: str,
        *,
        body: V2ApisStagesRequestUpdateStage | V2ApisStagesRequestUpdateStageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateStageResponse:
        """Updates a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores,
                or be $default. Maximum length is 128 characters.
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
            await self._with_raw_response.update_stage_amazon_api_gateway_stages_api(
                api_id, stage_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStagesApiWithRawResponse:
        return self._with_raw_response


class StagesApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stage(
        self,
        rest_api_id: str,
        *,
        body: RestapisStagesRequest | RestapisStagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Stage, CreateStageErrorBody]:
        """Creates a new Stage resource that references a pre-existing Deployment for the API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/stages"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisStagesRequest | RestapisStagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Stage],
            error_mapper=create_stage_error_mapper,
            request_options=request_options,
        )

    def create_stage_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        *,
        body: V2ApisStagesRequest | V2ApisStagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStageResponse, CreateStageAmazonApiGatewayStagesApiErrorBody]:
        """Creates a Stage for an API.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/stages"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisStagesRequest | V2ApisStagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateStageResponse],
            error_mapper=create_stage_amazon_api_gateway_stages_api_error_mapper,
            request_options=request_options,
        )

    def delete_stage(
        self, rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteStageErrorBody]:
        """Deletes a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("stageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_stage_error_mapper,
            request_options=request_options,
        )

    def delete_stage_amazon_api_gateway_stages_api(
        self, api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteStageAmazonApiGatewayStagesApiErrorBody]:
        """Deletes a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}"),
            path_params=[param[str]("ApiId", api_id), param[str]("StageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_stage_amazon_api_gateway_stages_api_error_mapper,
            request_options=request_options,
        )

    def get_stage(
        self, rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Stage, GetStageErrorBody]:
        """Gets information about a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("stageName", stage_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Stage],
            error_mapper=get_stage_error_mapper,
            request_options=request_options,
        )

    def get_stage_amazon_api_gateway_stages_api(
        self, api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetStageResponse, GetStageAmazonApiGatewayStagesApiErrorBody]:
        """Gets a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}"),
            path_params=[param[str]("ApiId", api_id), param[str]("StageName", stage_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStageResponse],
            error_mapper=get_stage_amazon_api_gateway_stages_api_error_mapper,
            request_options=request_options,
        )

    def get_stages(
        self, rest_api_id: str, *, deployment_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Stages, GetStagesErrorBody]:
        """Gets information about one or more Stage resources.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The stages' deployment identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/stages"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("deploymentId", deployment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Stages],
            error_mapper=get_stages_error_mapper,
            request_options=request_options,
        )

    def get_stages_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStagesResponse, GetStagesAmazonApiGatewayStagesApiErrorBody]:
        """Gets the Stages for an API.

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
            url_template=self._server.default("/v2/apis/{ApiId}/stages"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStagesResponse],
            error_mapper=get_stages_amazon_api_gateway_stages_api_error_mapper,
            request_options=request_options,
        )

    def update_stage(
        self,
        rest_api_id: str,
        stage_name: str,
        *,
        body: RestapisStagesRequestUpdateStage | RestapisStagesRequestUpdateStageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Stage, UpdateStageErrorBody]:
        """Changes information about a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to change information about.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("stageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisStagesRequestUpdateStage | RestapisStagesRequestUpdateStageDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Stage],
            error_mapper=update_stage_error_mapper,
            request_options=request_options,
        )

    def update_stage_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        stage_name: str,
        *,
        body: V2ApisStagesRequestUpdateStage | V2ApisStagesRequestUpdateStageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateStageResponse, UpdateStageAmazonApiGatewayStagesApiErrorBody]:
        """Updates a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores,
                or be $default. Maximum length is 128 characters.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}"),
            path_params=[param[str]("ApiId", api_id), param[str]("StageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisStagesRequestUpdateStage | V2ApisStagesRequestUpdateStageDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateStageResponse],
            error_mapper=update_stage_amazon_api_gateway_stages_api_error_mapper,
            request_options=request_options,
        )


class AsyncStagesApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stage(
        self,
        rest_api_id: str,
        *,
        body: RestapisStagesRequest | RestapisStagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Stage, CreateStageErrorBody]:
        """Creates a new Stage resource that references a pre-existing Deployment for the API.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/stages"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisStagesRequest | RestapisStagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Stage],
            error_mapper=create_stage_error_mapper,
            request_options=request_options,
        )

    async def create_stage_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        *,
        body: V2ApisStagesRequest | V2ApisStagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStageResponse, CreateStageAmazonApiGatewayStagesApiErrorBody]:
        """Creates a Stage for an API.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/stages"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisStagesRequest | V2ApisStagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateStageResponse],
            error_mapper=create_stage_amazon_api_gateway_stages_api_error_mapper,
            request_options=request_options,
        )

    async def delete_stage(
        self, rest_api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteStageErrorBody]:
        """Deletes a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("stageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_stage_error_mapper,
            request_options=request_options,
        )

    async def delete_stage_amazon_api_gateway_stages_api(
        self, api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteStageAmazonApiGatewayStagesApiErrorBody]:
        """Deletes a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}"),
            path_params=[param[str]("ApiId", api_id), param[str]("StageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_stage_amazon_api_gateway_stages_api_error_mapper,
            request_options=request_options,
        )

    async def get_stage(
        self, rest_api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Stage, GetStageErrorBody]:
        """Gets information about a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("stageName", stage_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Stage],
            error_mapper=get_stage_error_mapper,
            request_options=request_options,
        )

    async def get_stage_amazon_api_gateway_stages_api(
        self, api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetStageResponse, GetStageAmazonApiGatewayStagesApiErrorBody]:
        """Gets a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}"),
            path_params=[param[str]("ApiId", api_id), param[str]("StageName", stage_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStageResponse],
            error_mapper=get_stage_amazon_api_gateway_stages_api_error_mapper,
            request_options=request_options,
        )

    async def get_stages(
        self,
        rest_api_id: str,
        *,
        deployment_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Stages, GetStagesErrorBody]:
        """Gets information about one or more Stage resources.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            deployment_id: The stages' deployment identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/stages"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("deploymentId", deployment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Stages],
            error_mapper=get_stages_error_mapper,
            request_options=request_options,
        )

    async def get_stages_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStagesResponse, GetStagesAmazonApiGatewayStagesApiErrorBody]:
        """Gets the Stages for an API.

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
            url_template=self._server.default("/v2/apis/{ApiId}/stages"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStagesResponse],
            error_mapper=get_stages_amazon_api_gateway_stages_api_error_mapper,
            request_options=request_options,
        )

    async def update_stage(
        self,
        rest_api_id: str,
        stage_name: str,
        *,
        body: RestapisStagesRequestUpdateStage | RestapisStagesRequestUpdateStageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Stage, UpdateStageErrorBody]:
        """Changes information about a Stage resource.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage resource to change information about.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("stageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisStagesRequestUpdateStage | RestapisStagesRequestUpdateStageDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Stage],
            error_mapper=update_stage_error_mapper,
            request_options=request_options,
        )

    async def update_stage_amazon_api_gateway_stages_api(
        self,
        api_id: str,
        stage_name: str,
        *,
        body: V2ApisStagesRequestUpdateStage | V2ApisStagesRequestUpdateStageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateStageResponse, UpdateStageAmazonApiGatewayStagesApiErrorBody]:
        """Updates a Stage.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores,
                or be $default. Maximum length is 128 characters.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}"),
            path_params=[param[str]("ApiId", api_id), param[str]("StageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisStagesRequestUpdateStage | V2ApisStagesRequestUpdateStageDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateStageResponse],
            error_mapper=update_stage_amazon_api_gateway_stages_api_error_mapper,
            request_options=request_options,
        )
