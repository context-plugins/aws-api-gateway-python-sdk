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
from ..errors.create_domain_name_access_association_error import (
    CreateDomainNameAccessAssociationErrorBody,
    create_domain_name_access_association_error_mapper,
)
from ..errors.delete_domain_name_access_association_error import (
    DeleteDomainNameAccessAssociationErrorBody,
    delete_domain_name_access_association_error_mapper,
)
from ..errors.get_domain_name_access_associations_error import (
    GetDomainNameAccessAssociationsErrorBody,
    get_domain_name_access_associations_error_mapper,
)
from ..models.domain_name_access_association import DomainNameAccessAssociation
from ..models.domain_name_access_associations import DomainNameAccessAssociations
from ..models.domainnameaccessassociations_request import (
    DomainnameaccessassociationsRequest,
    DomainnameaccessassociationsRequestDict,
)
from ..models.enums.resource_owner import ResourceOwnerOrStr
from ..server.server import Server


class DomainnameaccessassociationsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainnameaccessassociationsApiWithRawResponse(client, server, auth)

    def create_domain_name_access_association(
        self,
        *,
        body: DomainnameaccessassociationsRequest | DomainnameaccessassociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DomainNameAccessAssociation:
        """Creates a domain name access association resource between an access association source and a private custom
        domain name.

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
        return unwrap(
            self._with_raw_response.create_domain_name_access_association(body=body, request_options=request_options)
        )

    def delete_domain_name_access_association(
        self, domain_name_access_association_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the DomainNameAccessAssociation resource. Only the AWS account that created the
        DomainNameAccessAssociation resource can delete it. To stop an access association source in another AWS account
        from accessing your private custom domain name, use the RejectDomainNameAccessAssociation operation.

        Args:
            domain_name_access_association_arn: The ARN of the domain name access association resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_domain_name_access_association(
                domain_name_access_association_arn, request_options=request_options
            ),
        )

    def get_domain_name_access_associations(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        resource_owner: ResourceOwnerOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DomainNameAccessAssociations:
        """Represents a collection on DomainNameAccessAssociations resources.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            resource_owner: The owner of the domain name access association. Use SELF to only list the domain name
                access associations owned by your own account. Use OTHER_ACCOUNTS to list the domain name access
                associations with your private custom domain names that are owned by other AWS accounts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_domain_name_access_associations(
                position=position, limit=limit, resource_owner=resource_owner, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DomainnameaccessassociationsApiWithRawResponse:
        return self._with_raw_response


class AsyncDomainnameaccessassociationsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainnameaccessassociationsApiWithRawResponse(client, server, auth)

    async def create_domain_name_access_association(
        self,
        *,
        body: DomainnameaccessassociationsRequest | DomainnameaccessassociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DomainNameAccessAssociation:
        """Creates a domain name access association resource between an access association source and a private custom
        domain name.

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
        return unwrap(
            await self._with_raw_response.create_domain_name_access_association(
                body=body, request_options=request_options
            ),
        )

    async def delete_domain_name_access_association(
        self, domain_name_access_association_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the DomainNameAccessAssociation resource. Only the AWS account that created the
        DomainNameAccessAssociation resource can delete it. To stop an access association source in another AWS account
        from accessing your private custom domain name, use the RejectDomainNameAccessAssociation operation.

        Args:
            domain_name_access_association_arn: The ARN of the domain name access association resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_domain_name_access_association(
                domain_name_access_association_arn, request_options=request_options
            ),
        )

    async def get_domain_name_access_associations(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        resource_owner: ResourceOwnerOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DomainNameAccessAssociations:
        """Represents a collection on DomainNameAccessAssociations resources.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            resource_owner: The owner of the domain name access association. Use SELF to only list the domain name
                access associations owned by your own account. Use OTHER_ACCOUNTS to list the domain name access
                associations with your private custom domain names that are owned by other AWS accounts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_domain_name_access_associations(
                position=position, limit=limit, resource_owner=resource_owner, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDomainnameaccessassociationsApiWithRawResponse:
        return self._with_raw_response


class DomainnameaccessassociationsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain_name_access_association(
        self,
        *,
        body: DomainnameaccessassociationsRequest | DomainnameaccessassociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainNameAccessAssociation, CreateDomainNameAccessAssociationErrorBody]:
        """Creates a domain name access association resource between an access association source and a private custom
        domain name.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/domainnameaccessassociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainnameaccessassociationsRequest | DomainnameaccessassociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DomainNameAccessAssociation],
            error_mapper=create_domain_name_access_association_error_mapper,
            request_options=request_options,
        )

    def delete_domain_name_access_association(
        self, domain_name_access_association_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDomainNameAccessAssociationErrorBody]:
        """Deletes the DomainNameAccessAssociation resource. Only the AWS account that created the
        DomainNameAccessAssociation resource can delete it. To stop an access association source in another AWS account
        from accessing your private custom domain name, use the RejectDomainNameAccessAssociation operation.

        Args:
            domain_name_access_association_arn: The ARN of the domain name access association resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/domainnameaccessassociations/{domainNameAccessAssociationArn}"),
            path_params=[param[str]("domainNameAccessAssociationArn", domain_name_access_association_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_domain_name_access_association_error_mapper,
            request_options=request_options,
        )

    def get_domain_name_access_associations(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        resource_owner: ResourceOwnerOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainNameAccessAssociations, GetDomainNameAccessAssociationsErrorBody]:
        """Represents a collection on DomainNameAccessAssociations resources.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            resource_owner: The owner of the domain name access association. Use SELF to only list the domain name
                access associations owned by your own account. Use OTHER_ACCOUNTS to list the domain name access
                associations with your private custom domain names that are owned by other AWS accounts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainnameaccessassociations"),
            query_params=[
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[ResourceOwnerOrStr | None]("resourceOwner", resource_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DomainNameAccessAssociations],
            error_mapper=get_domain_name_access_associations_error_mapper,
            request_options=request_options,
        )


class AsyncDomainnameaccessassociationsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain_name_access_association(
        self,
        *,
        body: DomainnameaccessassociationsRequest | DomainnameaccessassociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainNameAccessAssociation, CreateDomainNameAccessAssociationErrorBody]:
        """Creates a domain name access association resource between an access association source and a private custom
        domain name.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/domainnameaccessassociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainnameaccessassociationsRequest | DomainnameaccessassociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DomainNameAccessAssociation],
            error_mapper=create_domain_name_access_association_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_name_access_association(
        self, domain_name_access_association_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDomainNameAccessAssociationErrorBody]:
        """Deletes the DomainNameAccessAssociation resource. Only the AWS account that created the
        DomainNameAccessAssociation resource can delete it. To stop an access association source in another AWS account
        from accessing your private custom domain name, use the RejectDomainNameAccessAssociation operation.

        Args:
            domain_name_access_association_arn: The ARN of the domain name access association resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/domainnameaccessassociations/{domainNameAccessAssociationArn}"),
            path_params=[param[str]("domainNameAccessAssociationArn", domain_name_access_association_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_domain_name_access_association_error_mapper,
            request_options=request_options,
        )

    async def get_domain_name_access_associations(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        resource_owner: ResourceOwnerOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DomainNameAccessAssociations, GetDomainNameAccessAssociationsErrorBody]:
        """Represents a collection on DomainNameAccessAssociations resources.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            resource_owner: The owner of the domain name access association. Use SELF to only list the domain name
                access associations owned by your own account. Use OTHER_ACCOUNTS to list the domain name access
                associations with your private custom domain names that are owned by other AWS accounts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainnameaccessassociations"),
            query_params=[
                param[str | None]("position", position),
                param[int | None]("limit", limit),
                param[ResourceOwnerOrStr | None]("resourceOwner", resource_owner),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DomainNameAccessAssociations],
            error_mapper=get_domain_name_access_associations_error_mapper,
            request_options=request_options,
        )
