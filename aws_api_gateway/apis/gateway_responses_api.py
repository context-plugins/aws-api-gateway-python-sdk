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
from ..errors.delete_gateway_response_error import DeleteGatewayResponseErrorBody, delete_gateway_response_error_mapper
from ..errors.get_gateway_response_error import GetGatewayResponseErrorBody, get_gateway_response_error_mapper
from ..errors.get_gateway_responses_error import GetGatewayResponsesErrorBody, get_gateway_responses_error_mapper
from ..errors.put_gateway_response_error import PutGatewayResponseErrorBody, put_gateway_response_error_mapper
from ..errors.update_gateway_response_error import UpdateGatewayResponseErrorBody, update_gateway_response_error_mapper
from ..models.enums.response_type_variant_ucpdqj import ResponseTypeVariantUcpdqjOrStr
from ..models.gateway_response import GatewayResponse
from ..models.gateway_responses import GatewayResponses
from ..models.restapis_gatewayresponses_request import (
    RestapisGatewayresponsesRequest,
    RestapisGatewayresponsesRequestDict,
)
from ..models.restapis_gatewayresponses_request_update_gateway_response import (
    RestapisGatewayresponsesRequestUpdateGatewayResponse,
    RestapisGatewayresponsesRequestUpdateGatewayResponseDict,
)
from ..server.server import Server


class GatewayResponsesApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GatewayResponsesApiWithRawResponse(client, server, auth)

    def delete_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Clears any customization of a GatewayResponse of a specified response type on the given RestApi and resets it
        with the default settings.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_gateway_response(rest_api_id, response_type, request_options=request_options)
        )

    def get_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GatewayResponse:
        """Gets a GatewayResponse of a specified response type on the given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_gateway_response(rest_api_id, response_type, request_options=request_options)
        )

    def get_gateway_responses(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GatewayResponses:
        """Gets the GatewayResponses collection on the given RestApi. If an API developer has not added any definitions
        for gateway responses, the result will be the API Gateway-generated default GatewayResponses collection for the
        supported response types.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            position: The current pagination position in the paged result set. The GatewayResponse collection does not
                support pagination and the position does not apply here.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500. The GatewayResponses collection does not support pagination and the limit does not apply here.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_gateway_responses(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    def put_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        body: RestapisGatewayresponsesRequest | RestapisGatewayresponsesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GatewayResponse:
        """Creates a customization of a GatewayResponse of a specified response type and status code on the given
        RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse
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
            self._with_raw_response.put_gateway_response(
                rest_api_id, response_type, body=body, request_options=request_options
            ),
        )

    def update_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        body: (
            RestapisGatewayresponsesRequestUpdateGatewayResponse
            | RestapisGatewayresponsesRequestUpdateGatewayResponseDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GatewayResponse:
        """Updates a GatewayResponse of a specified response type on the given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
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
            self._with_raw_response.update_gateway_response(
                rest_api_id, response_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> GatewayResponsesApiWithRawResponse:
        return self._with_raw_response


class AsyncGatewayResponsesApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGatewayResponsesApiWithRawResponse(client, server, auth)

    async def delete_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Clears any customization of a GatewayResponse of a specified response type on the given RestApi and resets it
        with the default settings.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_gateway_response(
                rest_api_id, response_type, request_options=request_options
            ),
        )

    async def get_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GatewayResponse:
        """Gets a GatewayResponse of a specified response type on the given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_gateway_response(
                rest_api_id, response_type, request_options=request_options
            ),
        )

    async def get_gateway_responses(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GatewayResponses:
        """Gets the GatewayResponses collection on the given RestApi. If an API developer has not added any definitions
        for gateway responses, the result will be the API Gateway-generated default GatewayResponses collection for the
        supported response types.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            position: The current pagination position in the paged result set. The GatewayResponse collection does not
                support pagination and the position does not apply here.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500. The GatewayResponses collection does not support pagination and the limit does not apply here.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_gateway_responses(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    async def put_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        body: RestapisGatewayresponsesRequest | RestapisGatewayresponsesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GatewayResponse:
        """Creates a customization of a GatewayResponse of a specified response type and status code on the given
        RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse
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
            await self._with_raw_response.put_gateway_response(
                rest_api_id, response_type, body=body, request_options=request_options
            ),
        )

    async def update_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        body: (
            RestapisGatewayresponsesRequestUpdateGatewayResponse
            | RestapisGatewayresponsesRequestUpdateGatewayResponseDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GatewayResponse:
        """Updates a GatewayResponse of a specified response type on the given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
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
            await self._with_raw_response.update_gateway_response(
                rest_api_id, response_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGatewayResponsesApiWithRawResponse:
        return self._with_raw_response


class GatewayResponsesApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteGatewayResponseErrorBody]:
        """Clears any customization of a GatewayResponse of a specified response type on the given RestApi and resets it
        with the default settings.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/gatewayresponses/{responseType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[ResponseTypeVariantUcpdqjOrStr]("responseType", response_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_gateway_response_error_mapper,
            request_options=request_options,
        )

    def get_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GatewayResponse, GetGatewayResponseErrorBody]:
        """Gets a GatewayResponse of a specified response type on the given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/gatewayresponses/{responseType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[ResponseTypeVariantUcpdqjOrStr]("responseType", response_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GatewayResponse],
            error_mapper=get_gateway_response_error_mapper,
            request_options=request_options,
        )

    def get_gateway_responses(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GatewayResponses, GetGatewayResponsesErrorBody]:
        """Gets the GatewayResponses collection on the given RestApi. If an API developer has not added any definitions
        for gateway responses, the result will be the API Gateway-generated default GatewayResponses collection for the
        supported response types.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            position: The current pagination position in the paged result set. The GatewayResponse collection does not
                support pagination and the position does not apply here.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500. The GatewayResponses collection does not support pagination and the limit does not apply here.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/gatewayresponses"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GatewayResponses],
            error_mapper=get_gateway_responses_error_mapper,
            request_options=request_options,
        )

    def put_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        body: RestapisGatewayresponsesRequest | RestapisGatewayresponsesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GatewayResponse, PutGatewayResponseErrorBody]:
        """Creates a customization of a GatewayResponse of a specified response type and status code on the given
        RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/restapis/{restApiId}/gatewayresponses/{responseType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[ResponseTypeVariantUcpdqjOrStr]("responseType", response_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisGatewayresponsesRequest | RestapisGatewayresponsesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GatewayResponse],
            error_mapper=put_gateway_response_error_mapper,
            request_options=request_options,
        )

    def update_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        body: (
            RestapisGatewayresponsesRequestUpdateGatewayResponse
            | RestapisGatewayresponsesRequestUpdateGatewayResponseDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GatewayResponse, UpdateGatewayResponseErrorBody]:
        """Updates a GatewayResponse of a specified response type on the given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/gatewayresponses/{responseType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[ResponseTypeVariantUcpdqjOrStr]("responseType", response_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisGatewayresponsesRequestUpdateGatewayResponse
                    | RestapisGatewayresponsesRequestUpdateGatewayResponseDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GatewayResponse],
            error_mapper=update_gateway_response_error_mapper,
            request_options=request_options,
        )


class AsyncGatewayResponsesApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteGatewayResponseErrorBody]:
        """Clears any customization of a GatewayResponse of a specified response type on the given RestApi and resets it
        with the default settings.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/gatewayresponses/{responseType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[ResponseTypeVariantUcpdqjOrStr]("responseType", response_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_gateway_response_error_mapper,
            request_options=request_options,
        )

    async def get_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GatewayResponse, GetGatewayResponseErrorBody]:
        """Gets a GatewayResponse of a specified response type on the given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/gatewayresponses/{responseType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[ResponseTypeVariantUcpdqjOrStr]("responseType", response_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GatewayResponse],
            error_mapper=get_gateway_response_error_mapper,
            request_options=request_options,
        )

    async def get_gateway_responses(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GatewayResponses, GetGatewayResponsesErrorBody]:
        """Gets the GatewayResponses collection on the given RestApi. If an API developer has not added any definitions
        for gateway responses, the result will be the API Gateway-generated default GatewayResponses collection for the
        supported response types.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            position: The current pagination position in the paged result set. The GatewayResponse collection does not
                support pagination and the position does not apply here.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500. The GatewayResponses collection does not support pagination and the limit does not apply here.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/gatewayresponses"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GatewayResponses],
            error_mapper=get_gateway_responses_error_mapper,
            request_options=request_options,
        )

    async def put_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        body: RestapisGatewayresponsesRequest | RestapisGatewayresponsesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GatewayResponse, PutGatewayResponseErrorBody]:
        """Creates a customization of a GatewayResponse of a specified response type and status code on the given
        RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/restapis/{restApiId}/gatewayresponses/{responseType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[ResponseTypeVariantUcpdqjOrStr]("responseType", response_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisGatewayresponsesRequest | RestapisGatewayresponsesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GatewayResponse],
            error_mapper=put_gateway_response_error_mapper,
            request_options=request_options,
        )

    async def update_gateway_response(
        self,
        rest_api_id: str,
        response_type: ResponseTypeVariantUcpdqjOrStr,
        *,
        body: (
            RestapisGatewayresponsesRequestUpdateGatewayResponse
            | RestapisGatewayresponsesRequestUpdateGatewayResponseDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GatewayResponse, UpdateGatewayResponseErrorBody]:
        """Updates a GatewayResponse of a specified response type on the given RestApi.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            response_type: The response type of the associated GatewayResponse.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/gatewayresponses/{responseType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[ResponseTypeVariantUcpdqjOrStr]("responseType", response_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisGatewayresponsesRequestUpdateGatewayResponse
                    | RestapisGatewayresponsesRequestUpdateGatewayResponseDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GatewayResponse],
            error_mapper=update_gateway_response_error_mapper,
            request_options=request_options,
        )
