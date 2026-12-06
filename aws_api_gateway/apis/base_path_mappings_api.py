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
from ..errors.create_base_path_mapping_error import (
    CreateBasePathMappingErrorBody,
    create_base_path_mapping_error_mapper,
)
from ..errors.delete_base_path_mapping_error import (
    DeleteBasePathMappingErrorBody,
    delete_base_path_mapping_error_mapper,
)
from ..errors.get_base_path_mapping_error import GetBasePathMappingErrorBody, get_base_path_mapping_error_mapper
from ..errors.get_base_path_mappings_error import GetBasePathMappingsErrorBody, get_base_path_mappings_error_mapper
from ..errors.update_base_path_mapping_error import (
    UpdateBasePathMappingErrorBody,
    update_base_path_mapping_error_mapper,
)
from ..models.base_path_mapping import BasePathMapping
from ..models.base_path_mappings import BasePathMappings
from ..models.domainnames_basepathmappings_request import (
    DomainnamesBasepathmappingsRequest,
    DomainnamesBasepathmappingsRequestDict,
)
from ..models.domainnames_basepathmappings_request_update_base_path_mapping import (
    DomainnamesBasepathmappingsRequestUpdateBasePathMapping,
    DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict,
)
from ..server.server import Server


class BasePathMappingsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BasePathMappingsApiWithRawResponse(client, server, auth)

    def create_base_path_mapping(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: DomainnamesBasepathmappingsRequest | DomainnamesBasepathmappingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BasePathMapping:
        """Creates a new BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to create.
            domain_name_id: The identifier for the domain name resource. Required for private custom domain names.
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
            self._with_raw_response.create_base_path_mapping(
                domain_name, domain_name_id=domain_name_id, body=body, request_options=request_options
            ),
        )

    def delete_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to delete.
            base_path: The base path name of the BasePathMapping resource to delete. To specify an empty base path, set
                this parameter to '(none)'.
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
            self._with_raw_response.delete_base_path_mapping(
                domain_name, base_path, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    def get_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BasePathMapping:
        """Describe a BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to be described.
            base_path: The base path name that callers of the API must provide as part of the URL after the domain name.
                This value must be unique for all of the mappings across a single API. Specify '(none)' if you do not
                want callers to specify any base path name after the domain name.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_base_path_mapping(
                domain_name, base_path, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    def get_base_path_mappings(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BasePathMappings:
        """Represents a collection of BasePathMapping resources.

        Args:
            domain_name: The domain name of a BasePathMapping resource.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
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
            self._with_raw_response.get_base_path_mappings(
                domain_name,
                domain_name_id=domain_name_id,
                position=position,
                limit=limit,
                request_options=request_options,
            ),
        )

    def update_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        body: (
            DomainnamesBasepathmappingsRequestUpdateBasePathMapping
            | DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BasePathMapping:
        """Changes information about the BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to change.
            base_path: The base path of the BasePathMapping resource to change. To specify an empty base path, set this
                parameter to '(none)'.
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
            self._with_raw_response.update_base_path_mapping(
                domain_name, base_path, domain_name_id=domain_name_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> BasePathMappingsApiWithRawResponse:
        return self._with_raw_response


class AsyncBasePathMappingsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBasePathMappingsApiWithRawResponse(client, server, auth)

    async def create_base_path_mapping(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: DomainnamesBasepathmappingsRequest | DomainnamesBasepathmappingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BasePathMapping:
        """Creates a new BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to create.
            domain_name_id: The identifier for the domain name resource. Required for private custom domain names.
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
            await self._with_raw_response.create_base_path_mapping(
                domain_name, domain_name_id=domain_name_id, body=body, request_options=request_options
            ),
        )

    async def delete_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to delete.
            base_path: The base path name of the BasePathMapping resource to delete. To specify an empty base path, set
                this parameter to '(none)'.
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
            await self._with_raw_response.delete_base_path_mapping(
                domain_name, base_path, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    async def get_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BasePathMapping:
        """Describe a BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to be described.
            base_path: The base path name that callers of the API must provide as part of the URL after the domain name.
                This value must be unique for all of the mappings across a single API. Specify '(none)' if you do not
                want callers to specify any base path name after the domain name.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_base_path_mapping(
                domain_name, base_path, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    async def get_base_path_mappings(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BasePathMappings:
        """Represents a collection of BasePathMapping resources.

        Args:
            domain_name: The domain name of a BasePathMapping resource.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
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
            await self._with_raw_response.get_base_path_mappings(
                domain_name,
                domain_name_id=domain_name_id,
                position=position,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def update_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        body: (
            DomainnamesBasepathmappingsRequestUpdateBasePathMapping
            | DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BasePathMapping:
        """Changes information about the BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to change.
            base_path: The base path of the BasePathMapping resource to change. To specify an empty base path, set this
                parameter to '(none)'.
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
            await self._with_raw_response.update_base_path_mapping(
                domain_name, base_path, domain_name_id=domain_name_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBasePathMappingsApiWithRawResponse:
        return self._with_raw_response


class BasePathMappingsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_base_path_mapping(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: DomainnamesBasepathmappingsRequest | DomainnamesBasepathmappingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BasePathMapping, CreateBasePathMappingErrorBody]:
        """Creates a new BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to create.
            domain_name_id: The identifier for the domain name resource. Required for private custom domain names.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/domainnames/{domainName}/basepathmappings"),
            path_params=[param[str]("domainName", domain_name)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainnamesBasepathmappingsRequest | DomainnamesBasepathmappingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BasePathMapping],
            error_mapper=create_base_path_mapping_error_mapper,
            request_options=request_options,
        )

    def delete_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteBasePathMappingErrorBody]:
        """Deletes the BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to delete.
            base_path: The base path name of the BasePathMapping resource to delete. To specify an empty base path, set
                this parameter to '(none)'.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/domainnames/{domainName}/basepathmappings/{basePath}"),
            path_params=[param[str]("domainName", domain_name), param[str]("basePath", base_path)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_base_path_mapping_error_mapper,
            request_options=request_options,
        )

    def get_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BasePathMapping, GetBasePathMappingErrorBody]:
        """Describe a BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to be described.
            base_path: The base path name that callers of the API must provide as part of the URL after the domain name.
                This value must be unique for all of the mappings across a single API. Specify '(none)' if you do not
                want callers to specify any base path name after the domain name.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainnames/{domainName}/basepathmappings/{basePath}"),
            path_params=[param[str]("domainName", domain_name), param[str]("basePath", base_path)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BasePathMapping],
            error_mapper=get_base_path_mapping_error_mapper,
            request_options=request_options,
        )

    def get_base_path_mappings(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BasePathMappings, GetBasePathMappingsErrorBody]:
        """Represents a collection of BasePathMapping resources.

        Args:
            domain_name: The domain name of a BasePathMapping resource.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainnames/{domainName}/basepathmappings"),
            path_params=[param[str]("domainName", domain_name)],
            query_params=[
                param[str | None]("domainNameId", domain_name_id),
                param[str | None]("position", position),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BasePathMappings],
            error_mapper=get_base_path_mappings_error_mapper,
            request_options=request_options,
        )

    def update_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        body: (
            DomainnamesBasepathmappingsRequestUpdateBasePathMapping
            | DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BasePathMapping, UpdateBasePathMappingErrorBody]:
        """Changes information about the BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to change.
            base_path: The base path of the BasePathMapping resource to change. To specify an empty base path, set this
                parameter to '(none)'.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/domainnames/{domainName}/basepathmappings/{basePath}"),
            path_params=[param[str]("domainName", domain_name), param[str]("basePath", base_path)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DomainnamesBasepathmappingsRequestUpdateBasePathMapping
                    | DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BasePathMapping],
            error_mapper=update_base_path_mapping_error_mapper,
            request_options=request_options,
        )


class AsyncBasePathMappingsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_base_path_mapping(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: DomainnamesBasepathmappingsRequest | DomainnamesBasepathmappingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BasePathMapping, CreateBasePathMappingErrorBody]:
        """Creates a new BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to create.
            domain_name_id: The identifier for the domain name resource. Required for private custom domain names.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/domainnames/{domainName}/basepathmappings"),
            path_params=[param[str]("domainName", domain_name)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainnamesBasepathmappingsRequest | DomainnamesBasepathmappingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BasePathMapping],
            error_mapper=create_base_path_mapping_error_mapper,
            request_options=request_options,
        )

    async def delete_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteBasePathMappingErrorBody]:
        """Deletes the BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to delete.
            base_path: The base path name of the BasePathMapping resource to delete. To specify an empty base path, set
                this parameter to '(none)'.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/domainnames/{domainName}/basepathmappings/{basePath}"),
            path_params=[param[str]("domainName", domain_name), param[str]("basePath", base_path)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_base_path_mapping_error_mapper,
            request_options=request_options,
        )

    async def get_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BasePathMapping, GetBasePathMappingErrorBody]:
        """Describe a BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to be described.
            base_path: The base path name that callers of the API must provide as part of the URL after the domain name.
                This value must be unique for all of the mappings across a single API. Specify '(none)' if you do not
                want callers to specify any base path name after the domain name.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainnames/{domainName}/basepathmappings/{basePath}"),
            path_params=[param[str]("domainName", domain_name), param[str]("basePath", base_path)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BasePathMapping],
            error_mapper=get_base_path_mapping_error_mapper,
            request_options=request_options,
        )

    async def get_base_path_mappings(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BasePathMappings, GetBasePathMappingsErrorBody]:
        """Represents a collection of BasePathMapping resources.

        Args:
            domain_name: The domain name of a BasePathMapping resource.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainnames/{domainName}/basepathmappings"),
            path_params=[param[str]("domainName", domain_name)],
            query_params=[
                param[str | None]("domainNameId", domain_name_id),
                param[str | None]("position", position),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BasePathMappings],
            error_mapper=get_base_path_mappings_error_mapper,
            request_options=request_options,
        )

    async def update_base_path_mapping(
        self,
        domain_name: str,
        base_path: str,
        *,
        domain_name_id: str | None = None,
        body: (
            DomainnamesBasepathmappingsRequestUpdateBasePathMapping
            | DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BasePathMapping, UpdateBasePathMappingErrorBody]:
        """Changes information about the BasePathMapping resource.

        Args:
            domain_name: The domain name of the BasePathMapping resource to change.
            base_path: The base path of the BasePathMapping resource to change. To specify an empty base path, set this
                parameter to '(none)'.
            domain_name_id: The identifier for the domain name resource. Supported only for private custom domain names.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/domainnames/{domainName}/basepathmappings/{basePath}"),
            path_params=[param[str]("domainName", domain_name), param[str]("basePath", base_path)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DomainnamesBasepathmappingsRequestUpdateBasePathMapping
                    | DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BasePathMapping],
            error_mapper=update_base_path_mapping_error_mapper,
            request_options=request_options,
        )
