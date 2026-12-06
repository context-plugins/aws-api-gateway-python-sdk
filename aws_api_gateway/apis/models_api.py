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
from ..errors.create_model_amazon_api_gateway_models_api_error import (
    CreateModelAmazonApiGatewayModelsApiErrorBody,
    create_model_amazon_api_gateway_models_api_error_mapper,
)
from ..errors.create_model_error import CreateModelErrorBody, create_model_error_mapper
from ..errors.delete_model_amazon_api_gateway_models_api_error import (
    DeleteModelAmazonApiGatewayModelsApiErrorBody,
    delete_model_amazon_api_gateway_models_api_error_mapper,
)
from ..errors.delete_model_error import DeleteModelErrorBody, delete_model_error_mapper
from ..errors.get_model_amazon_api_gateway_models_api_error import (
    GetModelAmazonApiGatewayModelsApiErrorBody,
    get_model_amazon_api_gateway_models_api_error_mapper,
)
from ..errors.get_model_error import GetModelErrorBody, get_model_error_mapper
from ..errors.get_models_amazon_api_gateway_models_api_error import (
    GetModelsAmazonApiGatewayModelsApiErrorBody,
    get_models_amazon_api_gateway_models_api_error_mapper,
)
from ..errors.get_models_error import GetModelsErrorBody, get_models_error_mapper
from ..errors.update_model_amazon_api_gateway_models_api_error import (
    UpdateModelAmazonApiGatewayModelsApiErrorBody,
    update_model_amazon_api_gateway_models_api_error_mapper,
)
from ..errors.update_model_error import UpdateModelErrorBody, update_model_error_mapper
from ..models.create_model_response import CreateModelResponse
from ..models.get_model_response import GetModelResponse
from ..models.get_models_response import GetModelsResponse
from ..models.model import Model
from ..models.models_model import ModelsModel
from ..models.restapis_models_request import RestapisModelsRequest, RestapisModelsRequestDict
from ..models.restapis_models_request_update_model import (
    RestapisModelsRequestUpdateModel,
    RestapisModelsRequestUpdateModelDict,
)
from ..models.update_model_response import UpdateModelResponse
from ..models.v2_apis_models_request import V2ApisModelsRequest, V2ApisModelsRequestDict
from ..models.v2_apis_models_request_update_model import (
    V2ApisModelsRequestUpdateModel,
    V2ApisModelsRequestUpdateModelDict,
)
from ..server.server import Server


class ModelsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ModelsApiWithRawResponse(client, server, auth)

    def create_model(
        self,
        rest_api_id: str,
        *,
        body: RestapisModelsRequest | RestapisModelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Model:
        """Adds a new Model resource to an existing RestApi resource.

        Args:
            rest_api_id: The RestApi identifier under which the Model will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.create_model(rest_api_id, body=body, request_options=request_options))

    def create_model_amazon_api_gateway_models_api(
        self,
        api_id: str,
        *,
        body: V2ApisModelsRequest | V2ApisModelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateModelResponse:
        """Creates a Model for an API.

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
            self._with_raw_response.create_model_amazon_api_gateway_models_api(
                api_id, body=body, request_options=request_options
            ),
        )

    def delete_model(
        self, rest_api_id: str, model_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a model.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_model(rest_api_id, model_name, request_options=request_options))

    def delete_model_amazon_api_gateway_models_api(
        self, api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_model_amazon_api_gateway_models_api(
                api_id, model_id, request_options=request_options
            ),
        )

    def get_model(
        self,
        rest_api_id: str,
        model_name: str,
        *,
        flatten: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Model:
        """Describes an existing model defined for a RestApi resource.

        Args:
            rest_api_id: The RestApi identifier under which the Model exists.
            model_name: The name of the model as an identifier.
            flatten: A query parameter of a Boolean value to resolve (true) all external model references and returns a
                flattened model schema or not (false) The default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_model(rest_api_id, model_name, flatten=flatten, request_options=request_options)
        )

    def get_model_amazon_api_gateway_models_api(
        self, api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetModelResponse:
        """Gets a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_model_amazon_api_gateway_models_api(
                api_id, model_id, request_options=request_options
            ),
        )

    def get_models(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ModelsModel:
        """Describes existing Models defined for a RestApi resource.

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
            self._with_raw_response.get_models(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    def get_models_amazon_api_gateway_models_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetModelsResponse:
        """Gets the Models for an API.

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
            self._with_raw_response.get_models_amazon_api_gateway_models_api(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_model(
        self,
        rest_api_id: str,
        model_name: str,
        *,
        body: RestapisModelsRequestUpdateModel | RestapisModelsRequestUpdateModelDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Model:
        """Changes information about a model. The maximum size of the model is 400 KB.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model to update.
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
            self._with_raw_response.update_model(rest_api_id, model_name, body=body, request_options=request_options)
        )

    def update_model_amazon_api_gateway_models_api(
        self,
        api_id: str,
        model_id: str,
        *,
        body: V2ApisModelsRequestUpdateModel | V2ApisModelsRequestUpdateModelDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateModelResponse:
        """Updates a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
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
            self._with_raw_response.update_model_amazon_api_gateway_models_api(
                api_id, model_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ModelsApiWithRawResponse:
        return self._with_raw_response


class AsyncModelsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncModelsApiWithRawResponse(client, server, auth)

    async def create_model(
        self,
        rest_api_id: str,
        *,
        body: RestapisModelsRequest | RestapisModelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Model:
        """Adds a new Model resource to an existing RestApi resource.

        Args:
            rest_api_id: The RestApi identifier under which the Model will be created.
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
            await self._with_raw_response.create_model(rest_api_id, body=body, request_options=request_options)
        )

    async def create_model_amazon_api_gateway_models_api(
        self,
        api_id: str,
        *,
        body: V2ApisModelsRequest | V2ApisModelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateModelResponse:
        """Creates a Model for an API.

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
            await self._with_raw_response.create_model_amazon_api_gateway_models_api(
                api_id, body=body, request_options=request_options
            ),
        )

    async def delete_model(
        self, rest_api_id: str, model_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a model.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_model(rest_api_id, model_name, request_options=request_options)
        )

    async def delete_model_amazon_api_gateway_models_api(
        self, api_id: str, model_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_model_amazon_api_gateway_models_api(
                api_id, model_id, request_options=request_options
            ),
        )

    async def get_model(
        self,
        rest_api_id: str,
        model_name: str,
        *,
        flatten: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Model:
        """Describes an existing model defined for a RestApi resource.

        Args:
            rest_api_id: The RestApi identifier under which the Model exists.
            model_name: The name of the model as an identifier.
            flatten: A query parameter of a Boolean value to resolve (true) all external model references and returns a
                flattened model schema or not (false) The default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_model(
                rest_api_id, model_name, flatten=flatten, request_options=request_options
            ),
        )

    async def get_model_amazon_api_gateway_models_api(
        self, api_id: str, model_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetModelResponse:
        """Gets a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_model_amazon_api_gateway_models_api(
                api_id, model_id, request_options=request_options
            ),
        )

    async def get_models(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ModelsModel:
        """Describes existing Models defined for a RestApi resource.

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
            await self._with_raw_response.get_models(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    async def get_models_amazon_api_gateway_models_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetModelsResponse:
        """Gets the Models for an API.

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
            await self._with_raw_response.get_models_amazon_api_gateway_models_api(
                api_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_model(
        self,
        rest_api_id: str,
        model_name: str,
        *,
        body: RestapisModelsRequestUpdateModel | RestapisModelsRequestUpdateModelDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Model:
        """Changes information about a model. The maximum size of the model is 400 KB.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model to update.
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
            await self._with_raw_response.update_model(
                rest_api_id, model_name, body=body, request_options=request_options
            ),
        )

    async def update_model_amazon_api_gateway_models_api(
        self,
        api_id: str,
        model_id: str,
        *,
        body: V2ApisModelsRequestUpdateModel | V2ApisModelsRequestUpdateModelDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateModelResponse:
        """Updates a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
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
            await self._with_raw_response.update_model_amazon_api_gateway_models_api(
                api_id, model_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncModelsApiWithRawResponse:
        return self._with_raw_response


class ModelsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_model(
        self,
        rest_api_id: str,
        *,
        body: RestapisModelsRequest | RestapisModelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Model, CreateModelErrorBody]:
        """Adds a new Model resource to an existing RestApi resource.

        Args:
            rest_api_id: The RestApi identifier under which the Model will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/models"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisModelsRequest | RestapisModelsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Model],
            error_mapper=create_model_error_mapper,
            request_options=request_options,
        )

    def create_model_amazon_api_gateway_models_api(
        self,
        api_id: str,
        *,
        body: V2ApisModelsRequest | V2ApisModelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateModelResponse, CreateModelAmazonApiGatewayModelsApiErrorBody]:
        """Creates a Model for an API.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/models"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisModelsRequest | V2ApisModelsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateModelResponse],
            error_mapper=create_model_amazon_api_gateway_models_api_error_mapper,
            request_options=request_options,
        )

    def delete_model(
        self, rest_api_id: str, model_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteModelErrorBody]:
        """Deletes a model.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/models/{modelName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("modelName", model_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_model_error_mapper,
            request_options=request_options,
        )

    def delete_model_amazon_api_gateway_models_api(
        self, api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteModelAmazonApiGatewayModelsApiErrorBody]:
        """Deletes a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/models/{ModelId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("ModelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_model_amazon_api_gateway_models_api_error_mapper,
            request_options=request_options,
        )

    def get_model(
        self,
        rest_api_id: str,
        model_name: str,
        *,
        flatten: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Model, GetModelErrorBody]:
        """Describes an existing model defined for a RestApi resource.

        Args:
            rest_api_id: The RestApi identifier under which the Model exists.
            model_name: The name of the model as an identifier.
            flatten: A query parameter of a Boolean value to resolve (true) all external model references and returns a
                flattened model schema or not (false) The default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/models/{modelName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("modelName", model_name)],
            query_params=[param[bool | None]("flatten", flatten)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Model],
            error_mapper=get_model_error_mapper,
            request_options=request_options,
        )

    def get_model_amazon_api_gateway_models_api(
        self, api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelResponse, GetModelAmazonApiGatewayModelsApiErrorBody]:
        """Gets a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/models/{ModelId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("ModelId", model_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetModelResponse],
            error_mapper=get_model_amazon_api_gateway_models_api_error_mapper,
            request_options=request_options,
        )

    def get_models(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ModelsModel, GetModelsErrorBody]:
        """Describes existing Models defined for a RestApi resource.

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
            url_template=self._server.default("/restapis/{restApiId}/models"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ModelsModel],
            error_mapper=get_models_error_mapper,
            request_options=request_options,
        )

    def get_models_amazon_api_gateway_models_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetModelsResponse, GetModelsAmazonApiGatewayModelsApiErrorBody]:
        """Gets the Models for an API.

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
            url_template=self._server.default("/v2/apis/{ApiId}/models"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetModelsResponse],
            error_mapper=get_models_amazon_api_gateway_models_api_error_mapper,
            request_options=request_options,
        )

    def update_model(
        self,
        rest_api_id: str,
        model_name: str,
        *,
        body: RestapisModelsRequestUpdateModel | RestapisModelsRequestUpdateModelDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Model, UpdateModelErrorBody]:
        """Changes information about a model. The maximum size of the model is 400 KB.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/models/{modelName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("modelName", model_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisModelsRequestUpdateModel | RestapisModelsRequestUpdateModelDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Model],
            error_mapper=update_model_error_mapper,
            request_options=request_options,
        )

    def update_model_amazon_api_gateway_models_api(
        self,
        api_id: str,
        model_id: str,
        *,
        body: V2ApisModelsRequestUpdateModel | V2ApisModelsRequestUpdateModelDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateModelResponse, UpdateModelAmazonApiGatewayModelsApiErrorBody]:
        """Updates a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/models/{ModelId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("ModelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisModelsRequestUpdateModel | V2ApisModelsRequestUpdateModelDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateModelResponse],
            error_mapper=update_model_amazon_api_gateway_models_api_error_mapper,
            request_options=request_options,
        )


class AsyncModelsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_model(
        self,
        rest_api_id: str,
        *,
        body: RestapisModelsRequest | RestapisModelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Model, CreateModelErrorBody]:
        """Adds a new Model resource to an existing RestApi resource.

        Args:
            rest_api_id: The RestApi identifier under which the Model will be created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/models"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisModelsRequest | RestapisModelsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Model],
            error_mapper=create_model_error_mapper,
            request_options=request_options,
        )

    async def create_model_amazon_api_gateway_models_api(
        self,
        api_id: str,
        *,
        body: V2ApisModelsRequest | V2ApisModelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateModelResponse, CreateModelAmazonApiGatewayModelsApiErrorBody]:
        """Creates a Model for an API.

        Args:
            api_id: The API identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/apis/{ApiId}/models"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisModelsRequest | V2ApisModelsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateModelResponse],
            error_mapper=create_model_amazon_api_gateway_models_api_error_mapper,
            request_options=request_options,
        )

    async def delete_model(
        self, rest_api_id: str, model_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteModelErrorBody]:
        """Deletes a model.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/models/{modelName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("modelName", model_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_model_error_mapper,
            request_options=request_options,
        )

    async def delete_model_amazon_api_gateway_models_api(
        self, api_id: str, model_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteModelAmazonApiGatewayModelsApiErrorBody]:
        """Deletes a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/models/{ModelId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("ModelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_model_amazon_api_gateway_models_api_error_mapper,
            request_options=request_options,
        )

    async def get_model(
        self,
        rest_api_id: str,
        model_name: str,
        *,
        flatten: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Model, GetModelErrorBody]:
        """Describes an existing model defined for a RestApi resource.

        Args:
            rest_api_id: The RestApi identifier under which the Model exists.
            model_name: The name of the model as an identifier.
            flatten: A query parameter of a Boolean value to resolve (true) all external model references and returns a
                flattened model schema or not (false) The default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/models/{modelName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("modelName", model_name)],
            query_params=[param[bool | None]("flatten", flatten)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Model],
            error_mapper=get_model_error_mapper,
            request_options=request_options,
        )

    async def get_model_amazon_api_gateway_models_api(
        self, api_id: str, model_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelResponse, GetModelAmazonApiGatewayModelsApiErrorBody]:
        """Gets a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/models/{ModelId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("ModelId", model_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetModelResponse],
            error_mapper=get_model_amazon_api_gateway_models_api_error_mapper,
            request_options=request_options,
        )

    async def get_models(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ModelsModel, GetModelsErrorBody]:
        """Describes existing Models defined for a RestApi resource.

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
            url_template=self._server.default("/restapis/{restApiId}/models"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ModelsModel],
            error_mapper=get_models_error_mapper,
            request_options=request_options,
        )

    async def get_models_amazon_api_gateway_models_api(
        self,
        api_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetModelsResponse, GetModelsAmazonApiGatewayModelsApiErrorBody]:
        """Gets the Models for an API.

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
            url_template=self._server.default("/v2/apis/{ApiId}/models"),
            path_params=[param[str]("ApiId", api_id)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetModelsResponse],
            error_mapper=get_models_amazon_api_gateway_models_api_error_mapper,
            request_options=request_options,
        )

    async def update_model(
        self,
        rest_api_id: str,
        model_name: str,
        *,
        body: RestapisModelsRequestUpdateModel | RestapisModelsRequestUpdateModelDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Model, UpdateModelErrorBody]:
        """Changes information about a model. The maximum size of the model is 400 KB.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/models/{modelName}"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("modelName", model_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisModelsRequestUpdateModel | RestapisModelsRequestUpdateModelDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Model],
            error_mapper=update_model_error_mapper,
            request_options=request_options,
        )

    async def update_model_amazon_api_gateway_models_api(
        self,
        api_id: str,
        model_id: str,
        *,
        body: V2ApisModelsRequestUpdateModel | V2ApisModelsRequestUpdateModelDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateModelResponse, UpdateModelAmazonApiGatewayModelsApiErrorBody]:
        """Updates a Model.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/apis/{ApiId}/models/{ModelId}"),
            path_params=[param[str]("ApiId", api_id), param[str]("ModelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ApisModelsRequestUpdateModel | V2ApisModelsRequestUpdateModelDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateModelResponse],
            error_mapper=update_model_amazon_api_gateway_models_api_error_mapper,
            request_options=request_options,
        )
