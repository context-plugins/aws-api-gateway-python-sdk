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
from ..errors.create_documentation_part_error import (
    CreateDocumentationPartErrorBody,
    create_documentation_part_error_mapper,
)
from ..errors.create_documentation_version_error import (
    CreateDocumentationVersionErrorBody,
    create_documentation_version_error_mapper,
)
from ..errors.delete_documentation_part_error import (
    DeleteDocumentationPartErrorBody,
    delete_documentation_part_error_mapper,
)
from ..errors.delete_documentation_version_error import (
    DeleteDocumentationVersionErrorBody,
    delete_documentation_version_error_mapper,
)
from ..errors.get_documentation_part_error import GetDocumentationPartErrorBody, get_documentation_part_error_mapper
from ..errors.get_documentation_parts_error import GetDocumentationPartsErrorBody, get_documentation_parts_error_mapper
from ..errors.get_documentation_version_error import (
    GetDocumentationVersionErrorBody,
    get_documentation_version_error_mapper,
)
from ..errors.get_documentation_versions_error import (
    GetDocumentationVersionsErrorBody,
    get_documentation_versions_error_mapper,
)
from ..errors.import_documentation_parts_error import (
    ImportDocumentationPartsErrorBody,
    import_documentation_parts_error_mapper,
)
from ..errors.update_documentation_part_error import (
    UpdateDocumentationPartErrorBody,
    update_documentation_part_error_mapper,
)
from ..errors.update_documentation_version_error import (
    UpdateDocumentationVersionErrorBody,
    update_documentation_version_error_mapper,
)
from ..models.documentation_part import DocumentationPart
from ..models.documentation_part_ids import DocumentationPartIds
from ..models.documentation_parts import DocumentationParts
from ..models.documentation_version import DocumentationVersion
from ..models.documentation_versions import DocumentationVersions
from ..models.enums.location_status import LocationStatusOrStr
from ..models.enums.mode import ModeOrStr
from ..models.enums.type_get_documentation_parts import TypeGetDocumentationPartsOrStr
from ..models.restapis_documentation_parts_request import (
    RestapisDocumentationPartsRequest,
    RestapisDocumentationPartsRequestDict,
)
from ..models.restapis_documentation_parts_request_update_documentation_part import (
    RestapisDocumentationPartsRequestUpdateDocumentationPart,
    RestapisDocumentationPartsRequestUpdateDocumentationPartDict,
)
from ..models.restapis_documentation_versions_request import (
    RestapisDocumentationVersionsRequest,
    RestapisDocumentationVersionsRequestDict,
)
from ..models.restapis_documentation_versions_request_update_documentation_version import (
    RestapisDocumentationVersionsRequestUpdateDocumentationVersion,
    RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict,
)
from ..server.server import Server


class Documentation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DocumentationWithRawResponse(client, server, auth)

    def create_documentation_part(
        self,
        rest_api_id: str,
        *,
        body: RestapisDocumentationPartsRequest | RestapisDocumentationPartsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DocumentationPart:
        """Creates a documentation part.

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
            self._with_raw_response.create_documentation_part(rest_api_id, body=body, request_options=request_options)
        )

    def create_documentation_version(
        self,
        rest_api_id: str,
        *,
        body: RestapisDocumentationVersionsRequest | RestapisDocumentationVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DocumentationVersion:
        """Creates a documentation version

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
            self._with_raw_response.create_documentation_version(
                rest_api_id, body=body, request_options=request_options
            ),
        )

    def delete_documentation_part(
        self, rest_api_id: str, documentation_part_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a documentation part

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The identifier of the to-be-deleted documentation part.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_documentation_part(
                rest_api_id, documentation_part_id, request_options=request_options
            ),
        )

    def delete_documentation_version(
        self, rest_api_id: str, documentation_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of a to-be-deleted documentation snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_documentation_version(
                rest_api_id, documentation_version, request_options=request_options
            ),
        )

    def get_documentation_part(
        self, rest_api_id: str, documentation_part_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DocumentationPart:
        """Gets a documentation part.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_documentation_part(
                rest_api_id, documentation_part_id, request_options=request_options
            ),
        )

    def get_documentation_parts(
        self,
        rest_api_id: str,
        *,
        type_: TypeGetDocumentationPartsOrStr | None = None,
        name: str | None = None,
        path: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        location_status: LocationStatusOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DocumentationParts:
        """Gets documentation parts.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            type_: The type of API entities of the to-be-retrieved documentation parts.
            name: The name of API entities of the to-be-retrieved documentation parts.
            path: The path of API entities of the to-be-retrieved documentation parts.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            location_status: The status of the API documentation parts to retrieve. Valid values are DOCUMENTED for
                retrieving DocumentationPart resources with content and UNDOCUMENTED for DocumentationPart resources
                without content.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_documentation_parts(
                rest_api_id,
                type_=type_,
                name=name,
                path=path,
                position=position,
                limit=limit,
                location_status=location_status,
                request_options=request_options,
            ),
        )

    def get_documentation_version(
        self, rest_api_id: str, documentation_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DocumentationVersion:
        """Gets a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of the to-be-retrieved documentation snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``UnauthorizedException | NotFoundException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_documentation_version(
                rest_api_id, documentation_version, request_options=request_options
            ),
        )

    def get_documentation_versions(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DocumentationVersions:
        """Gets documentation versions.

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
            self._with_raw_response.get_documentation_versions(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    def import_documentation_parts(
        self,
        rest_api_id: str,
        *,
        mode: ModeOrStr | None = None,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DocumentationPartIds:
        """Imports documentation parts

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            mode: A query parameter to indicate whether to overwrite (overwrite) any existing DocumentationParts
                definition or to merge (merge) the new definition into the existing one. The default value is merge.
            failonwarnings: A query parameter to specify whether to rollback the documentation importation (true) or not
                (false) when a warning is encountered. The default value is false.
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
            self._with_raw_response.import_documentation_parts(
                rest_api_id, mode=mode, failonwarnings=failonwarnings, body=body, request_options=request_options
            ),
        )

    def update_documentation_part(
        self,
        rest_api_id: str,
        documentation_part_id: str,
        *,
        body: (
            RestapisDocumentationPartsRequestUpdateDocumentationPart
            | RestapisDocumentationPartsRequestUpdateDocumentationPartDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DocumentationPart:
        """Updates a documentation part.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The identifier of the to-be-updated documentation part.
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
            self._with_raw_response.update_documentation_part(
                rest_api_id, documentation_part_id, body=body, request_options=request_options
            ),
        )

    def update_documentation_version(
        self,
        rest_api_id: str,
        documentation_version: str,
        *,
        body: (
            RestapisDocumentationVersionsRequestUpdateDocumentationVersion
            | RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DocumentationVersion:
        """Updates a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of the to-be-updated documentation version.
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
            self._with_raw_response.update_documentation_version(
                rest_api_id, documentation_version, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DocumentationWithRawResponse:
        return self._with_raw_response


class AsyncDocumentation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDocumentationWithRawResponse(client, server, auth)

    async def create_documentation_part(
        self,
        rest_api_id: str,
        *,
        body: RestapisDocumentationPartsRequest | RestapisDocumentationPartsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DocumentationPart:
        """Creates a documentation part.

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
            await self._with_raw_response.create_documentation_part(
                rest_api_id, body=body, request_options=request_options
            ),
        )

    async def create_documentation_version(
        self,
        rest_api_id: str,
        *,
        body: RestapisDocumentationVersionsRequest | RestapisDocumentationVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DocumentationVersion:
        """Creates a documentation version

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
            await self._with_raw_response.create_documentation_version(
                rest_api_id, body=body, request_options=request_options
            ),
        )

    async def delete_documentation_part(
        self, rest_api_id: str, documentation_part_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a documentation part

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The identifier of the to-be-deleted documentation part.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_documentation_part(
                rest_api_id, documentation_part_id, request_options=request_options
            ),
        )

    async def delete_documentation_version(
        self, rest_api_id: str, documentation_version: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of a to-be-deleted documentation snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_documentation_version(
                rest_api_id, documentation_version, request_options=request_options
            ),
        )

    async def get_documentation_part(
        self, rest_api_id: str, documentation_part_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DocumentationPart:
        """Gets a documentation part.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_documentation_part(
                rest_api_id, documentation_part_id, request_options=request_options
            ),
        )

    async def get_documentation_parts(
        self,
        rest_api_id: str,
        *,
        type_: TypeGetDocumentationPartsOrStr | None = None,
        name: str | None = None,
        path: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        location_status: LocationStatusOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DocumentationParts:
        """Gets documentation parts.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            type_: The type of API entities of the to-be-retrieved documentation parts.
            name: The name of API entities of the to-be-retrieved documentation parts.
            path: The path of API entities of the to-be-retrieved documentation parts.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            location_status: The status of the API documentation parts to retrieve. Valid values are DOCUMENTED for
                retrieving DocumentationPart resources with content and UNDOCUMENTED for DocumentationPart resources
                without content.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_documentation_parts(
                rest_api_id,
                type_=type_,
                name=name,
                path=path,
                position=position,
                limit=limit,
                location_status=location_status,
                request_options=request_options,
            ),
        )

    async def get_documentation_version(
        self, rest_api_id: str, documentation_version: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DocumentationVersion:
        """Gets a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of the to-be-retrieved documentation snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``UnauthorizedException | NotFoundException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_documentation_version(
                rest_api_id, documentation_version, request_options=request_options
            ),
        )

    async def get_documentation_versions(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DocumentationVersions:
        """Gets documentation versions.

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
            await self._with_raw_response.get_documentation_versions(
                rest_api_id, position=position, limit=limit, request_options=request_options
            ),
        )

    async def import_documentation_parts(
        self,
        rest_api_id: str,
        *,
        mode: ModeOrStr | None = None,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DocumentationPartIds:
        """Imports documentation parts

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            mode: A query parameter to indicate whether to overwrite (overwrite) any existing DocumentationParts
                definition or to merge (merge) the new definition into the existing one. The default value is merge.
            failonwarnings: A query parameter to specify whether to rollback the documentation importation (true) or not
                (false) when a warning is encountered. The default value is false.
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
            await self._with_raw_response.import_documentation_parts(
                rest_api_id, mode=mode, failonwarnings=failonwarnings, body=body, request_options=request_options
            ),
        )

    async def update_documentation_part(
        self,
        rest_api_id: str,
        documentation_part_id: str,
        *,
        body: (
            RestapisDocumentationPartsRequestUpdateDocumentationPart
            | RestapisDocumentationPartsRequestUpdateDocumentationPartDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DocumentationPart:
        """Updates a documentation part.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The identifier of the to-be-updated documentation part.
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
            await self._with_raw_response.update_documentation_part(
                rest_api_id, documentation_part_id, body=body, request_options=request_options
            ),
        )

    async def update_documentation_version(
        self,
        rest_api_id: str,
        documentation_version: str,
        *,
        body: (
            RestapisDocumentationVersionsRequestUpdateDocumentationVersion
            | RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DocumentationVersion:
        """Updates a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of the to-be-updated documentation version.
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
            await self._with_raw_response.update_documentation_version(
                rest_api_id, documentation_version, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDocumentationWithRawResponse:
        return self._with_raw_response


class DocumentationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_documentation_part(
        self,
        rest_api_id: str,
        *,
        body: RestapisDocumentationPartsRequest | RestapisDocumentationPartsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationPart, CreateDocumentationPartErrorBody]:
        """Creates a documentation part.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisDocumentationPartsRequest | RestapisDocumentationPartsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DocumentationPart],
            error_mapper=create_documentation_part_error_mapper,
            request_options=request_options,
        )

    def create_documentation_version(
        self,
        rest_api_id: str,
        *,
        body: RestapisDocumentationVersionsRequest | RestapisDocumentationVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationVersion, CreateDocumentationVersionErrorBody]:
        """Creates a documentation version

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/documentation/versions"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisDocumentationVersionsRequest | RestapisDocumentationVersionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DocumentationVersion],
            error_mapper=create_documentation_version_error_mapper,
            request_options=request_options,
        )

    def delete_documentation_part(
        self, rest_api_id: str, documentation_part_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDocumentationPartErrorBody]:
        """Deletes a documentation part

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The identifier of the to-be-deleted documentation part.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts/{documentationPartId}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationPartId", documentation_part_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_documentation_part_error_mapper,
            request_options=request_options,
        )

    def delete_documentation_version(
        self, rest_api_id: str, documentation_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDocumentationVersionErrorBody]:
        """Deletes a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of a to-be-deleted documentation snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/documentation/versions/{documentationVersion}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationVersion", documentation_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_documentation_version_error_mapper,
            request_options=request_options,
        )

    def get_documentation_part(
        self, rest_api_id: str, documentation_part_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DocumentationPart, GetDocumentationPartErrorBody]:
        """Gets a documentation part.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts/{documentationPartId}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationPartId", documentation_part_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DocumentationPart],
            error_mapper=get_documentation_part_error_mapper,
            request_options=request_options,
        )

    def get_documentation_parts(
        self,
        rest_api_id: str,
        *,
        type_: TypeGetDocumentationPartsOrStr | None = None,
        name: str | None = None,
        path: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        location_status: LocationStatusOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationParts, GetDocumentationPartsErrorBody]:
        """Gets documentation parts.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            type_: The type of API entities of the to-be-retrieved documentation parts.
            name: The name of API entities of the to-be-retrieved documentation parts.
            path: The path of API entities of the to-be-retrieved documentation parts.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            location_status: The status of the API documentation parts to retrieve. Valid values are DOCUMENTED for
                retrieving DocumentationPart resources with content and UNDOCUMENTED for DocumentationPart resources
                without content.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[
                param[TypeGetDocumentationPartsOrStr | None]("type", type_),
                param[str | None]("name", name),
                param[str | None]("path", path),
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[LocationStatusOrStr | None]("locationStatus", location_status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DocumentationParts],
            error_mapper=get_documentation_parts_error_mapper,
            request_options=request_options,
        )

    def get_documentation_version(
        self, rest_api_id: str, documentation_version: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DocumentationVersion, GetDocumentationVersionErrorBody]:
        """Gets a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of the to-be-retrieved documentation snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/documentation/versions/{documentationVersion}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationVersion", documentation_version),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DocumentationVersion],
            error_mapper=get_documentation_version_error_mapper,
            request_options=request_options,
        )

    def get_documentation_versions(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationVersions, GetDocumentationVersionsErrorBody]:
        """Gets documentation versions.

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
            url_template=self._server.default("/restapis/{restApiId}/documentation/versions"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DocumentationVersions],
            error_mapper=get_documentation_versions_error_mapper,
            request_options=request_options,
        )

    def import_documentation_parts(
        self,
        rest_api_id: str,
        *,
        mode: ModeOrStr | None = None,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationPartIds, ImportDocumentationPartsErrorBody]:
        """Imports documentation parts

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            mode: A query parameter to indicate whether to overwrite (overwrite) any existing DocumentationParts
                definition or to merge (merge) the new definition into the existing one. The default value is merge.
            failonwarnings: A query parameter to specify whether to rollback the documentation importation (true) or not
                (false) when a warning is encountered. The default value is false.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[ModeOrStr | None]("mode", mode), param[bool | None]("failonwarnings", failonwarnings)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DocumentationPartIds],
            error_mapper=import_documentation_parts_error_mapper,
            request_options=request_options,
        )

    def update_documentation_part(
        self,
        rest_api_id: str,
        documentation_part_id: str,
        *,
        body: (
            RestapisDocumentationPartsRequestUpdateDocumentationPart
            | RestapisDocumentationPartsRequestUpdateDocumentationPartDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationPart, UpdateDocumentationPartErrorBody]:
        """Updates a documentation part.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The identifier of the to-be-updated documentation part.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts/{documentationPartId}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationPartId", documentation_part_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisDocumentationPartsRequestUpdateDocumentationPart
                    | RestapisDocumentationPartsRequestUpdateDocumentationPartDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DocumentationPart],
            error_mapper=update_documentation_part_error_mapper,
            request_options=request_options,
        )

    def update_documentation_version(
        self,
        rest_api_id: str,
        documentation_version: str,
        *,
        body: (
            RestapisDocumentationVersionsRequestUpdateDocumentationVersion
            | RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationVersion, UpdateDocumentationVersionErrorBody]:
        """Updates a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of the to-be-updated documentation version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/documentation/versions/{documentationVersion}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationVersion", documentation_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisDocumentationVersionsRequestUpdateDocumentationVersion
                    | RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DocumentationVersion],
            error_mapper=update_documentation_version_error_mapper,
            request_options=request_options,
        )


class AsyncDocumentationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_documentation_part(
        self,
        rest_api_id: str,
        *,
        body: RestapisDocumentationPartsRequest | RestapisDocumentationPartsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationPart, CreateDocumentationPartErrorBody]:
        """Creates a documentation part.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisDocumentationPartsRequest | RestapisDocumentationPartsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DocumentationPart],
            error_mapper=create_documentation_part_error_mapper,
            request_options=request_options,
        )

    async def create_documentation_version(
        self,
        rest_api_id: str,
        *,
        body: RestapisDocumentationVersionsRequest | RestapisDocumentationVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationVersion, CreateDocumentationVersionErrorBody]:
        """Creates a documentation version

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/restapis/{restApiId}/documentation/versions"),
            path_params=[param[str]("restApiId", rest_api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RestapisDocumentationVersionsRequest | RestapisDocumentationVersionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DocumentationVersion],
            error_mapper=create_documentation_version_error_mapper,
            request_options=request_options,
        )

    async def delete_documentation_part(
        self, rest_api_id: str, documentation_part_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDocumentationPartErrorBody]:
        """Deletes a documentation part

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The identifier of the to-be-deleted documentation part.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts/{documentationPartId}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationPartId", documentation_part_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_documentation_part_error_mapper,
            request_options=request_options,
        )

    async def delete_documentation_version(
        self, rest_api_id: str, documentation_version: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDocumentationVersionErrorBody]:
        """Deletes a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of a to-be-deleted documentation snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/restapis/{restApiId}/documentation/versions/{documentationVersion}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationVersion", documentation_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_documentation_version_error_mapper,
            request_options=request_options,
        )

    async def get_documentation_part(
        self, rest_api_id: str, documentation_part_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DocumentationPart, GetDocumentationPartErrorBody]:
        """Gets a documentation part.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The string identifier of the associated RestApi.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts/{documentationPartId}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationPartId", documentation_part_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DocumentationPart],
            error_mapper=get_documentation_part_error_mapper,
            request_options=request_options,
        )

    async def get_documentation_parts(
        self,
        rest_api_id: str,
        *,
        type_: TypeGetDocumentationPartsOrStr | None = None,
        name: str | None = None,
        path: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        location_status: LocationStatusOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationParts, GetDocumentationPartsErrorBody]:
        """Gets documentation parts.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            type_: The type of API entities of the to-be-retrieved documentation parts.
            name: The name of API entities of the to-be-retrieved documentation parts.
            path: The path of API entities of the to-be-retrieved documentation parts.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            location_status: The status of the API documentation parts to retrieve. Valid values are DOCUMENTED for
                retrieving DocumentationPart resources with content and UNDOCUMENTED for DocumentationPart resources
                without content.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[
                param[TypeGetDocumentationPartsOrStr | None]("type", type_),
                param[str | None]("name", name),
                param[str | None]("path", path),
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[LocationStatusOrStr | None]("locationStatus", location_status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DocumentationParts],
            error_mapper=get_documentation_parts_error_mapper,
            request_options=request_options,
        )

    async def get_documentation_version(
        self, rest_api_id: str, documentation_version: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DocumentationVersion, GetDocumentationVersionErrorBody]:
        """Gets a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of the to-be-retrieved documentation snapshot.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/documentation/versions/{documentationVersion}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationVersion", documentation_version),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DocumentationVersion],
            error_mapper=get_documentation_version_error_mapper,
            request_options=request_options,
        )

    async def get_documentation_versions(
        self,
        rest_api_id: str,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationVersions, GetDocumentationVersionsErrorBody]:
        """Gets documentation versions.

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
            url_template=self._server.default("/restapis/{restApiId}/documentation/versions"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DocumentationVersions],
            error_mapper=get_documentation_versions_error_mapper,
            request_options=request_options,
        )

    async def import_documentation_parts(
        self,
        rest_api_id: str,
        *,
        mode: ModeOrStr | None = None,
        failonwarnings: bool | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationPartIds, ImportDocumentationPartsErrorBody]:
        """Imports documentation parts

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            mode: A query parameter to indicate whether to overwrite (overwrite) any existing DocumentationParts
                definition or to merge (merge) the new definition into the existing one. The default value is merge.
            failonwarnings: A query parameter to specify whether to rollback the documentation importation (true) or not
                (false) when a warning is encountered. The default value is false.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts"),
            path_params=[param[str]("restApiId", rest_api_id)],
            query_params=[param[ModeOrStr | None]("mode", mode), param[bool | None]("failonwarnings", failonwarnings)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DocumentationPartIds],
            error_mapper=import_documentation_parts_error_mapper,
            request_options=request_options,
        )

    async def update_documentation_part(
        self,
        rest_api_id: str,
        documentation_part_id: str,
        *,
        body: (
            RestapisDocumentationPartsRequestUpdateDocumentationPart
            | RestapisDocumentationPartsRequestUpdateDocumentationPartDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationPart, UpdateDocumentationPartErrorBody]:
        """Updates a documentation part.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_part_id: The identifier of the to-be-updated documentation part.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/documentation/parts/{documentationPartId}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationPartId", documentation_part_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisDocumentationPartsRequestUpdateDocumentationPart
                    | RestapisDocumentationPartsRequestUpdateDocumentationPartDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DocumentationPart],
            error_mapper=update_documentation_part_error_mapper,
            request_options=request_options,
        )

    async def update_documentation_version(
        self,
        rest_api_id: str,
        documentation_version: str,
        *,
        body: (
            RestapisDocumentationVersionsRequestUpdateDocumentationVersion
            | RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DocumentationVersion, UpdateDocumentationVersionErrorBody]:
        """Updates a documentation version.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            documentation_version: The version identifier of the to-be-updated documentation version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/restapis/{restApiId}/documentation/versions/{documentationVersion}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("documentationVersion", documentation_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    RestapisDocumentationVersionsRequestUpdateDocumentationVersion
                    | RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DocumentationVersion],
            error_mapper=update_documentation_version_error_mapper,
            request_options=request_options,
        )
