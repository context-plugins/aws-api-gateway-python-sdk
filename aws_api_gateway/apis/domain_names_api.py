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
from ..errors.create_domain_name1_error import CreateDomainName1ErrorBody, create_domain_name1_error_mapper
from ..errors.create_domain_name_error import CreateDomainNameErrorBody, create_domain_name_error_mapper
from ..errors.delete_domain_name_amazon_api_gateway_domain_names_api_error import (
    DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody,
    delete_domain_name_amazon_api_gateway_domain_names_api_error_mapper,
)
from ..errors.delete_domain_name_error import DeleteDomainNameErrorBody, delete_domain_name_error_mapper
from ..errors.get_domain_name_amazon_api_gateway_domain_names_api_error import (
    GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody,
    get_domain_name_amazon_api_gateway_domain_names_api_error_mapper,
)
from ..errors.get_domain_name_error import GetDomainNameErrorBody, get_domain_name_error_mapper
from ..errors.get_domain_names_amazon_api_gateway_domain_names_api_error import (
    GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody,
    get_domain_names_amazon_api_gateway_domain_names_api_error_mapper,
)
from ..errors.get_domain_names_error import GetDomainNamesErrorBody, get_domain_names_error_mapper
from ..errors.update_domain_name_amazon_api_gateway_domain_names_api_error import (
    UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody,
    update_domain_name_amazon_api_gateway_domain_names_api_error_mapper,
)
from ..errors.update_domain_name_error import UpdateDomainNameErrorBody, update_domain_name_error_mapper
from ..models.create_domain_name_response import CreateDomainNameResponse
from ..models.domain_name import DomainName
from ..models.domain_names import DomainNames
from ..models.domainnames_request import DomainnamesRequest, DomainnamesRequestDict
from ..models.domainnames_request_update_domain_name import (
    DomainnamesRequestUpdateDomainName,
    DomainnamesRequestUpdateDomainNameDict,
)
from ..models.enums.resource_owner import ResourceOwnerOrStr
from ..models.get_domain_name_response import GetDomainNameResponse
from ..models.get_domain_names_response import GetDomainNamesResponse
from ..models.update_domain_name_response import UpdateDomainNameResponse
from ..models.v2_domainnames_request import V2DomainnamesRequest, V2DomainnamesRequestDict
from ..models.v2_domainnames_request_update_domain_name import (
    V2DomainnamesRequestUpdateDomainName,
    V2DomainnamesRequestUpdateDomainNameDict,
)
from ..server.server import Server


class DomainNamesApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainNamesApiWithRawResponse(client, server, auth)

    def create_domain_name(
        self,
        *,
        body: DomainnamesRequest | DomainnamesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DomainName:
        """Creates a new domain name.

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
        return unwrap(self._with_raw_response.create_domain_name(body=body, request_options=request_options))

    def create_domain_name1(
        self,
        *,
        body: V2DomainnamesRequest | V2DomainnamesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDomainNameResponse:
        """Creates a domain name.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException NotFoundException
                TooManyRequestsException ``error`` is ``ApigatewayBadRequestException | AccessDeniedException |
                ApigatewayNotFoundException | ApigatewayConflictException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.create_domain_name1(body=body, request_options=request_options))

    def delete_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the DomainName resource.

        Args:
            domain_name: The name of the DomainName resource to be deleted.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_domain_name(
                domain_name, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    def delete_domain_name_amazon_api_gateway_domain_names_api(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a domain name.

        Args:
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_domain_name_amazon_api_gateway_domain_names_api(
                domain_name, request_options=request_options
            ),
        )

    def get_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DomainName:
        """Represents a domain name that is contained in a simpler, more intuitive URL that can be called.

        Args:
            domain_name: The name of the DomainName resource.
            domain_name_id: The identifier for the domain name resource. Required for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_domain_name(
                domain_name, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    def get_domain_name_amazon_api_gateway_domain_names_api(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDomainNameResponse:
        """Gets a domain name.

        Args:
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_domain_name_amazon_api_gateway_domain_names_api(
                domain_name, request_options=request_options
            ),
        )

    def get_domain_names(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        resource_owner: ResourceOwnerOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DomainNames:
        """Represents a collection of DomainName resources.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            resource_owner: The owner of the domain name access association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_domain_names(
                position=position, limit=limit, resource_owner=resource_owner, request_options=request_options
            ),
        )

    def get_domain_names_amazon_api_gateway_domain_names_api(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDomainNamesResponse:
        """Gets the domain names for an AWS account.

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
            self._with_raw_response.get_domain_names_amazon_api_gateway_domain_names_api(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: DomainnamesRequestUpdateDomainName | DomainnamesRequestUpdateDomainNameDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DomainName:
        """Changes information about the DomainName resource.

        Args:
            domain_name: The name of the DomainName resource to be changed.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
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
            self._with_raw_response.update_domain_name(
                domain_name, domain_name_id=domain_name_id, body=body, request_options=request_options
            ),
        )

    def update_domain_name_amazon_api_gateway_domain_names_api(
        self,
        domain_name: str,
        *,
        body: V2DomainnamesRequestUpdateDomainName | V2DomainnamesRequestUpdateDomainNameDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDomainNameResponse:
        """Updates a domain name.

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
            self._with_raw_response.update_domain_name_amazon_api_gateway_domain_names_api(
                domain_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DomainNamesApiWithRawResponse:
        return self._with_raw_response


class AsyncDomainNamesApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainNamesApiWithRawResponse(client, server, auth)

    async def create_domain_name(
        self,
        *,
        body: DomainnamesRequest | DomainnamesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DomainName:
        """Creates a new domain name.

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
        return unwrap(await self._with_raw_response.create_domain_name(body=body, request_options=request_options))

    async def create_domain_name1(
        self,
        *,
        body: V2DomainnamesRequest | V2DomainnamesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDomainNameResponse:
        """Creates a domain name.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException NotFoundException
                TooManyRequestsException ``error`` is ``ApigatewayBadRequestException | AccessDeniedException |
                ApigatewayNotFoundException | ApigatewayConflictException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_domain_name1(body=body, request_options=request_options))

    async def delete_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the DomainName resource.

        Args:
            domain_name: The name of the DomainName resource to be deleted.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_domain_name(
                domain_name, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    async def delete_domain_name_amazon_api_gateway_domain_names_api(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a domain name.

        Args:
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_domain_name_amazon_api_gateway_domain_names_api(
                domain_name, request_options=request_options
            ),
        )

    async def get_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DomainName:
        """Represents a domain name that is contained in a simpler, more intuitive URL that can be called.

        Args:
            domain_name: The name of the DomainName resource.
            domain_name_id: The identifier for the domain name resource. Required for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_domain_name(
                domain_name, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    async def get_domain_name_amazon_api_gateway_domain_names_api(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDomainNameResponse:
        """Gets a domain name.

        Args:
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_domain_name_amazon_api_gateway_domain_names_api(
                domain_name, request_options=request_options
            ),
        )

    async def get_domain_names(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        resource_owner: ResourceOwnerOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DomainNames:
        """Represents a collection of DomainName resources.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            resource_owner: The owner of the domain name access association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_domain_names(
                position=position, limit=limit, resource_owner=resource_owner, request_options=request_options
            ),
        )

    async def get_domain_names_amazon_api_gateway_domain_names_api(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDomainNamesResponse:
        """Gets the domain names for an AWS account.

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
            await self._with_raw_response.get_domain_names_amazon_api_gateway_domain_names_api(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: DomainnamesRequestUpdateDomainName | DomainnamesRequestUpdateDomainNameDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DomainName:
        """Changes information about the DomainName resource.

        Args:
            domain_name: The name of the DomainName resource to be changed.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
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
            await self._with_raw_response.update_domain_name(
                domain_name, domain_name_id=domain_name_id, body=body, request_options=request_options
            ),
        )

    async def update_domain_name_amazon_api_gateway_domain_names_api(
        self,
        domain_name: str,
        *,
        body: V2DomainnamesRequestUpdateDomainName | V2DomainnamesRequestUpdateDomainNameDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDomainNameResponse:
        """Updates a domain name.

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
            await self._with_raw_response.update_domain_name_amazon_api_gateway_domain_names_api(
                domain_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDomainNamesApiWithRawResponse:
        return self._with_raw_response


class DomainNamesApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain_name(
        self,
        *,
        body: DomainnamesRequest | DomainnamesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainName, CreateDomainNameErrorBody]:
        """Creates a new domain name.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/domainnames"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainnamesRequest | DomainnamesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DomainName],
            error_mapper=create_domain_name_error_mapper,
            request_options=request_options,
        )

    def create_domain_name1(
        self,
        *,
        body: V2DomainnamesRequest | V2DomainnamesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainNameResponse, CreateDomainName1ErrorBody]:
        """Creates a domain name.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domainnames"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainnamesRequest | V2DomainnamesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDomainNameResponse],
            error_mapper=create_domain_name1_error_mapper,
            request_options=request_options,
        )

    def delete_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteDomainNameErrorBody]:
        """Deletes the DomainName resource.

        Args:
            domain_name: The name of the DomainName resource to be deleted.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/domainnames/{domainName}"),
            path_params=[param[str]("domainName", domain_name)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_domain_name_error_mapper,
            request_options=request_options,
        )

    def delete_domain_name_amazon_api_gateway_domain_names_api(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody]:
        """Deletes a domain name.

        Args:
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domainnames/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_domain_name_amazon_api_gateway_domain_names_api_error_mapper,
            request_options=request_options,
        )

    def get_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainName, GetDomainNameErrorBody]:
        """Represents a domain name that is contained in a simpler, more intuitive URL that can be called.

        Args:
            domain_name: The name of the DomainName resource.
            domain_name_id: The identifier for the domain name resource. Required for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainnames/{domainName}"),
            path_params=[param[str]("domainName", domain_name)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DomainName],
            error_mapper=get_domain_name_error_mapper,
            request_options=request_options,
        )

    def get_domain_name_amazon_api_gateway_domain_names_api(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainNameResponse, GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody]:
        """Gets a domain name.

        Args:
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domainnames/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDomainNameResponse],
            error_mapper=get_domain_name_amazon_api_gateway_domain_names_api_error_mapper,
            request_options=request_options,
        )

    def get_domain_names(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        resource_owner: ResourceOwnerOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainNames, GetDomainNamesErrorBody]:
        """Represents a collection of DomainName resources.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            resource_owner: The owner of the domain name access association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainnames"),
            query_params=[
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[ResourceOwnerOrStr | None]("resourceOwner", resource_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DomainNames],
            error_mapper=get_domain_names_error_mapper,
            request_options=request_options,
        )

    def get_domain_names_amazon_api_gateway_domain_names_api(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDomainNamesResponse, GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody]:
        """Gets the domain names for an AWS account.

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
            url_template=self._server.default("/v2/domainnames"),
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDomainNamesResponse],
            error_mapper=get_domain_names_amazon_api_gateway_domain_names_api_error_mapper,
            request_options=request_options,
        )

    def update_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: DomainnamesRequestUpdateDomainName | DomainnamesRequestUpdateDomainNameDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainName, UpdateDomainNameErrorBody]:
        """Changes information about the DomainName resource.

        Args:
            domain_name: The name of the DomainName resource to be changed.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/domainnames/{domainName}"),
            path_params=[param[str]("domainName", domain_name)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainnamesRequestUpdateDomainName | DomainnamesRequestUpdateDomainNameDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DomainName],
            error_mapper=update_domain_name_error_mapper,
            request_options=request_options,
        )

    def update_domain_name_amazon_api_gateway_domain_names_api(
        self,
        domain_name: str,
        *,
        body: V2DomainnamesRequestUpdateDomainName | V2DomainnamesRequestUpdateDomainNameDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainNameResponse, UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody]:
        """Updates a domain name.

        Args:
            domain_name: The domain name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domainnames/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainnamesRequestUpdateDomainName | V2DomainnamesRequestUpdateDomainNameDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDomainNameResponse],
            error_mapper=update_domain_name_amazon_api_gateway_domain_names_api_error_mapper,
            request_options=request_options,
        )


class AsyncDomainNamesApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain_name(
        self,
        *,
        body: DomainnamesRequest | DomainnamesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainName, CreateDomainNameErrorBody]:
        """Creates a new domain name.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/domainnames"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainnamesRequest | DomainnamesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DomainName],
            error_mapper=create_domain_name_error_mapper,
            request_options=request_options,
        )

    async def create_domain_name1(
        self,
        *,
        body: V2DomainnamesRequest | V2DomainnamesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainNameResponse, CreateDomainName1ErrorBody]:
        """Creates a domain name.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domainnames"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainnamesRequest | V2DomainnamesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDomainNameResponse],
            error_mapper=create_domain_name1_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteDomainNameErrorBody]:
        """Deletes the DomainName resource.

        Args:
            domain_name: The name of the DomainName resource to be deleted.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/domainnames/{domainName}"),
            path_params=[param[str]("domainName", domain_name)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_domain_name_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_name_amazon_api_gateway_domain_names_api(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody]:
        """Deletes a domain name.

        Args:
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domainnames/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_domain_name_amazon_api_gateway_domain_names_api_error_mapper,
            request_options=request_options,
        )

    async def get_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainName, GetDomainNameErrorBody]:
        """Represents a domain name that is contained in a simpler, more intuitive URL that can be called.

        Args:
            domain_name: The name of the DomainName resource.
            domain_name_id: The identifier for the domain name resource. Required for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainnames/{domainName}"),
            path_params=[param[str]("domainName", domain_name)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DomainName],
            error_mapper=get_domain_name_error_mapper,
            request_options=request_options,
        )

    async def get_domain_name_amazon_api_gateway_domain_names_api(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainNameResponse, GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody]:
        """Gets a domain name.

        Args:
            domain_name: The domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domainnames/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDomainNameResponse],
            error_mapper=get_domain_name_amazon_api_gateway_domain_names_api_error_mapper,
            request_options=request_options,
        )

    async def get_domain_names(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        resource_owner: ResourceOwnerOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainNames, GetDomainNamesErrorBody]:
        """Represents a collection of DomainName resources.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            resource_owner: The owner of the domain name access association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainnames"),
            query_params=[
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[ResourceOwnerOrStr | None]("resourceOwner", resource_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DomainNames],
            error_mapper=get_domain_names_error_mapper,
            request_options=request_options,
        )

    async def get_domain_names_amazon_api_gateway_domain_names_api(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDomainNamesResponse, GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody]:
        """Gets the domain names for an AWS account.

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
            url_template=self._server.default("/v2/domainnames"),
            query_params=[param[str | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDomainNamesResponse],
            error_mapper=get_domain_names_amazon_api_gateway_domain_names_api_error_mapper,
            request_options=request_options,
        )

    async def update_domain_name(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: DomainnamesRequestUpdateDomainName | DomainnamesRequestUpdateDomainNameDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainName, UpdateDomainNameErrorBody]:
        """Changes information about the DomainName resource.

        Args:
            domain_name: The name of the DomainName resource to be changed.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/domainnames/{domainName}"),
            path_params=[param[str]("domainName", domain_name)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainnamesRequestUpdateDomainName | DomainnamesRequestUpdateDomainNameDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DomainName],
            error_mapper=update_domain_name_error_mapper,
            request_options=request_options,
        )

    async def update_domain_name_amazon_api_gateway_domain_names_api(
        self,
        domain_name: str,
        *,
        body: V2DomainnamesRequestUpdateDomainName | V2DomainnamesRequestUpdateDomainNameDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainNameResponse, UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody]:
        """Updates a domain name.

        Args:
            domain_name: The domain name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/domainnames/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainnamesRequestUpdateDomainName | V2DomainnamesRequestUpdateDomainNameDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDomainNameResponse],
            error_mapper=update_domain_name_amazon_api_gateway_domain_names_api_error_mapper,
            request_options=request_options,
        )
