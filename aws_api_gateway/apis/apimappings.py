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
from ..errors.create_api_mapping_error import CreateApiMappingErrorBody, create_api_mapping_error_mapper
from ..errors.delete_api_mapping_error import DeleteApiMappingErrorBody, delete_api_mapping_error_mapper
from ..errors.get_api_mapping_error import GetApiMappingErrorBody, get_api_mapping_error_mapper
from ..errors.get_api_mappings_error import GetApiMappingsErrorBody, get_api_mappings_error_mapper
from ..errors.update_api_mapping_error import UpdateApiMappingErrorBody, update_api_mapping_error_mapper
from ..models.create_api_mapping_response import CreateApiMappingResponse
from ..models.get_api_mapping_response import GetApiMappingResponse
from ..models.get_api_mappings_response import GetApiMappingsResponse
from ..models.update_api_mapping_response import UpdateApiMappingResponse
from ..models.v2_domainnames_apimappings_request import (
    V2DomainnamesApimappingsRequest,
    V2DomainnamesApimappingsRequestDict,
)
from ..models.v2_domainnames_apimappings_request_update_api_mapping import (
    V2DomainnamesApimappingsRequestUpdateApiMapping,
    V2DomainnamesApimappingsRequestUpdateApiMappingDict,
)
from ..server.server import Server


class Apimappings:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApimappingsWithRawResponse(client, server, auth)

    def create_api_mapping(
        self,
        domain_name: str,
        *,
        body: V2DomainnamesApimappingsRequest | V2DomainnamesApimappingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateApiMappingResponse:
        """Creates an API mapping.

        Args:
            domain_name: The domain name.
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
            self._with_raw_response.create_api_mapping(domain_name, body=body, request_options=request_options)
        )

    def delete_api_mapping(
        self, api_mapping_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_api_mapping(api_mapping_id, domain_name, request_options=request_options)
        )

    def get_api_mapping(
        self, api_mapping_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetApiMappingResponse:
        """Gets an API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_api_mapping(api_mapping_id, domain_name, request_options=request_options)
        )

    def get_api_mappings(
        self,
        domain_name: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetApiMappingsResponse:
        """Gets API mappings.

        Args:
            domain_name: The domain name.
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
            self._with_raw_response.get_api_mappings(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_api_mapping(
        self,
        api_mapping_id: str,
        domain_name: str,
        *,
        body: (
            V2DomainnamesApimappingsRequestUpdateApiMapping | V2DomainnamesApimappingsRequestUpdateApiMappingDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateApiMappingResponse:
        """The API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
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
            self._with_raw_response.update_api_mapping(
                api_mapping_id, domain_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ApimappingsWithRawResponse:
        return self._with_raw_response


class AsyncApimappings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApimappingsWithRawResponse(client, server, auth)

    async def create_api_mapping(
        self,
        domain_name: str,
        *,
        body: V2DomainnamesApimappingsRequest | V2DomainnamesApimappingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateApiMappingResponse:
        """Creates an API mapping.

        Args:
            domain_name: The domain name.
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
            await self._with_raw_response.create_api_mapping(domain_name, body=body, request_options=request_options)
        )

    async def delete_api_mapping(
        self, api_mapping_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_api_mapping(
                api_mapping_id, domain_name, request_options=request_options
            ),
        )

    async def get_api_mapping(
        self, api_mapping_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetApiMappingResponse:
        """Gets an API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_mapping(api_mapping_id, domain_name, request_options=request_options)
        )

    async def get_api_mappings(
        self,
        domain_name: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetApiMappingsResponse:
        """Gets API mappings.

        Args:
            domain_name: The domain name.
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
            await self._with_raw_response.get_api_mappings(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_api_mapping(
        self,
        api_mapping_id: str,
        domain_name: str,
        *,
        body: (
            V2DomainnamesApimappingsRequestUpdateApiMapping | V2DomainnamesApimappingsRequestUpdateApiMappingDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateApiMappingResponse:
        """The API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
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
            await self._with_raw_response.update_api_mapping(
                api_mapping_id, domain_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncApimappingsWithRawResponse:
        return self._with_raw_response


class ApimappingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_api_mapping(
        self,
        domain_name: str,
        *,
        body: V2DomainnamesApimappingsRequest | V2DomainnamesApimappingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApiMappingResponse, CreateApiMappingErrorBody]:
        """Creates an API mapping.

        Args:
            domain_name: The domain name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domainnames/{DomainName}/apimappings"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainnamesApimappingsRequest | V2DomainnamesApimappingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateApiMappingResponse],
            error_mapper=create_api_mapping_error_mapper,
            request_options=request_options,
        )

    def delete_api_mapping(
        self, api_mapping_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteApiMappingErrorBody]:
        """Deletes an API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domainnames/{DomainName}/apimappings/{ApiMappingId}"),
            path_params=[param[str]("ApiMappingId", api_mapping_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_api_mapping_error_mapper,
            request_options=request_options,
        )

    def get_api_mapping(
        self, api_mapping_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetApiMappingResponse, GetApiMappingErrorBody]:
        """Gets an API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domainnames/{DomainName}/apimappings/{ApiMappingId}"),
            path_params=[param[str]("ApiMappingId", api_mapping_id), param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApiMappingResponse],
            error_mapper=get_api_mapping_error_mapper,
            request_options=request_options,
        )

    def get_api_mappings(
        self,
        domain_name: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetApiMappingsResponse, GetApiMappingsErrorBody]:
        """Gets API mappings.

        Args:
            domain_name: The domain name.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domainnames/{DomainName}/apimappings"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApiMappingsResponse],
            error_mapper=get_api_mappings_error_mapper,
            request_options=request_options,
        )

    def update_api_mapping(
        self,
        api_mapping_id: str,
        domain_name: str,
        *,
        body: (
            V2DomainnamesApimappingsRequestUpdateApiMapping | V2DomainnamesApimappingsRequestUpdateApiMappingDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApiMappingResponse, UpdateApiMappingErrorBody]:
        """The API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domainnames/{DomainName}/apimappings/{ApiMappingId}"),
            path_params=[param[str]("ApiMappingId", api_mapping_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainnamesApimappingsRequestUpdateApiMapping
                    | V2DomainnamesApimappingsRequestUpdateApiMappingDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateApiMappingResponse],
            error_mapper=update_api_mapping_error_mapper,
            request_options=request_options,
        )


class AsyncApimappingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_api_mapping(
        self,
        domain_name: str,
        *,
        body: V2DomainnamesApimappingsRequest | V2DomainnamesApimappingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApiMappingResponse, CreateApiMappingErrorBody]:
        """Creates an API mapping.

        Args:
            domain_name: The domain name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domainnames/{DomainName}/apimappings"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainnamesApimappingsRequest | V2DomainnamesApimappingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateApiMappingResponse],
            error_mapper=create_api_mapping_error_mapper,
            request_options=request_options,
        )

    async def delete_api_mapping(
        self, api_mapping_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteApiMappingErrorBody]:
        """Deletes an API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domainnames/{DomainName}/apimappings/{ApiMappingId}"),
            path_params=[param[str]("ApiMappingId", api_mapping_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_api_mapping_error_mapper,
            request_options=request_options,
        )

    async def get_api_mapping(
        self, api_mapping_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetApiMappingResponse, GetApiMappingErrorBody]:
        """Gets an API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domainnames/{DomainName}/apimappings/{ApiMappingId}"),
            path_params=[param[str]("ApiMappingId", api_mapping_id), param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApiMappingResponse],
            error_mapper=get_api_mapping_error_mapper,
            request_options=request_options,
        )

    async def get_api_mappings(
        self,
        domain_name: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetApiMappingsResponse, GetApiMappingsErrorBody]:
        """Gets API mappings.

        Args:
            domain_name: The domain name.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domainnames/{DomainName}/apimappings"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApiMappingsResponse],
            error_mapper=get_api_mappings_error_mapper,
            request_options=request_options,
        )

    async def update_api_mapping(
        self,
        api_mapping_id: str,
        domain_name: str,
        *,
        body: (
            V2DomainnamesApimappingsRequestUpdateApiMapping | V2DomainnamesApimappingsRequestUpdateApiMappingDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApiMappingResponse, UpdateApiMappingErrorBody]:
        """The API mapping.

        Args:
            api_mapping_id: The API mapping identifier.
            domain_name: The domain name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domainnames/{DomainName}/apimappings/{ApiMappingId}"),
            path_params=[param[str]("ApiMappingId", api_mapping_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainnamesApimappingsRequestUpdateApiMapping
                    | V2DomainnamesApimappingsRequestUpdateApiMappingDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateApiMappingResponse],
            error_mapper=update_api_mapping_error_mapper,
            request_options=request_options,
        )
