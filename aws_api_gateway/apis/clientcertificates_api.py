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
from ..errors.delete_client_certificate_error import (
    DeleteClientCertificateErrorBody,
    delete_client_certificate_error_mapper,
)
from ..errors.generate_client_certificate_error import (
    GenerateClientCertificateErrorBody,
    generate_client_certificate_error_mapper,
)
from ..errors.get_client_certificate_error import GetClientCertificateErrorBody, get_client_certificate_error_mapper
from ..errors.get_client_certificates_error import GetClientCertificatesErrorBody, get_client_certificates_error_mapper
from ..errors.update_client_certificate_error import (
    UpdateClientCertificateErrorBody,
    update_client_certificate_error_mapper,
)
from ..models.client_certificate import ClientCertificate
from ..models.client_certificates import ClientCertificates
from ..models.clientcertificates_request import ClientcertificatesRequest, ClientcertificatesRequestDict
from ..models.clientcertificates_request_generate_client_certificate import (
    ClientcertificatesRequestGenerateClientCertificate,
    ClientcertificatesRequestGenerateClientCertificateDict,
)
from ..server.server import Server


class ClientcertificatesApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClientcertificatesApiWithRawResponse(client, server, auth)

    def delete_client_certificate(
        self, client_certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_client_certificate(client_certificate_id, request_options=request_options)
        )

    def generate_client_certificate(
        self,
        *,
        body: (
            ClientcertificatesRequestGenerateClientCertificate
            | ClientcertificatesRequestGenerateClientCertificateDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ClientCertificate:
        """Generates a ClientCertificate resource.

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
        return unwrap(self._with_raw_response.generate_client_certificate(body=body, request_options=request_options))

    def get_client_certificate(
        self, client_certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ClientCertificate:
        """Gets information about the current ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_client_certificate(client_certificate_id, request_options=request_options)
        )

    def get_client_certificates(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ClientCertificates:
        """Gets a collection of ClientCertificate resources.

        Args:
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
            self._with_raw_response.get_client_certificates(
                position=position, limit=limit, request_options=request_options
            ),
        )

    def update_client_certificate(
        self,
        client_certificate_id: str,
        *,
        body: ClientcertificatesRequest | ClientcertificatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ClientCertificate:
        """Changes information about an ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be updated.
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
            self._with_raw_response.update_client_certificate(
                client_certificate_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ClientcertificatesApiWithRawResponse:
        return self._with_raw_response


class AsyncClientcertificatesApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClientcertificatesApiWithRawResponse(client, server, auth)

    async def delete_client_certificate(
        self, client_certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_client_certificate(
                client_certificate_id, request_options=request_options
            ),
        )

    async def generate_client_certificate(
        self,
        *,
        body: (
            ClientcertificatesRequestGenerateClientCertificate
            | ClientcertificatesRequestGenerateClientCertificateDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ClientCertificate:
        """Generates a ClientCertificate resource.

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
            await self._with_raw_response.generate_client_certificate(body=body, request_options=request_options)
        )

    async def get_client_certificate(
        self, client_certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ClientCertificate:
        """Gets information about the current ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_client_certificate(client_certificate_id, request_options=request_options)
        )

    async def get_client_certificates(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ClientCertificates:
        """Gets a collection of ClientCertificate resources.

        Args:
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
            await self._with_raw_response.get_client_certificates(
                position=position, limit=limit, request_options=request_options
            ),
        )

    async def update_client_certificate(
        self,
        client_certificate_id: str,
        *,
        body: ClientcertificatesRequest | ClientcertificatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ClientCertificate:
        """Changes information about an ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be updated.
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
            await self._with_raw_response.update_client_certificate(
                client_certificate_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncClientcertificatesApiWithRawResponse:
        return self._with_raw_response


class ClientcertificatesApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_client_certificate(
        self, client_certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteClientCertificateErrorBody]:
        """Deletes the ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/clientcertificates/{clientCertificateId}"),
            path_params=[param[str]("clientCertificateId", client_certificate_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_client_certificate_error_mapper,
            request_options=request_options,
        )

    def generate_client_certificate(
        self,
        *,
        body: (
            ClientcertificatesRequestGenerateClientCertificate
            | ClientcertificatesRequestGenerateClientCertificateDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientCertificate, GenerateClientCertificateErrorBody]:
        """Generates a ClientCertificate resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/clientcertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ClientcertificatesRequestGenerateClientCertificate
                    | ClientcertificatesRequestGenerateClientCertificateDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ClientCertificate],
            error_mapper=generate_client_certificate_error_mapper,
            request_options=request_options,
        )

    def get_client_certificate(
        self, client_certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ClientCertificate, GetClientCertificateErrorBody]:
        """Gets information about the current ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/clientcertificates/{clientCertificateId}"),
            path_params=[param[str]("clientCertificateId", client_certificate_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ClientCertificate],
            error_mapper=get_client_certificate_error_mapper,
            request_options=request_options,
        )

    def get_client_certificates(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientCertificates, GetClientCertificatesErrorBody]:
        """Gets a collection of ClientCertificate resources.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/clientcertificates"),
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ClientCertificates],
            error_mapper=get_client_certificates_error_mapper,
            request_options=request_options,
        )

    def update_client_certificate(
        self,
        client_certificate_id: str,
        *,
        body: ClientcertificatesRequest | ClientcertificatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientCertificate, UpdateClientCertificateErrorBody]:
        """Changes information about an ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/clientcertificates/{clientCertificateId}"),
            path_params=[param[str]("clientCertificateId", client_certificate_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClientcertificatesRequest | ClientcertificatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ClientCertificate],
            error_mapper=update_client_certificate_error_mapper,
            request_options=request_options,
        )


class AsyncClientcertificatesApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_client_certificate(
        self, client_certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteClientCertificateErrorBody]:
        """Deletes the ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/clientcertificates/{clientCertificateId}"),
            path_params=[param[str]("clientCertificateId", client_certificate_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_client_certificate_error_mapper,
            request_options=request_options,
        )

    async def generate_client_certificate(
        self,
        *,
        body: (
            ClientcertificatesRequestGenerateClientCertificate
            | ClientcertificatesRequestGenerateClientCertificateDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientCertificate, GenerateClientCertificateErrorBody]:
        """Generates a ClientCertificate resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/clientcertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ClientcertificatesRequestGenerateClientCertificate
                    | ClientcertificatesRequestGenerateClientCertificateDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ClientCertificate],
            error_mapper=generate_client_certificate_error_mapper,
            request_options=request_options,
        )

    async def get_client_certificate(
        self, client_certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ClientCertificate, GetClientCertificateErrorBody]:
        """Gets information about the current ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be described.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/clientcertificates/{clientCertificateId}"),
            path_params=[param[str]("clientCertificateId", client_certificate_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ClientCertificate],
            error_mapper=get_client_certificate_error_mapper,
            request_options=request_options,
        )

    async def get_client_certificates(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientCertificates, GetClientCertificatesErrorBody]:
        """Gets a collection of ClientCertificate resources.

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/clientcertificates"),
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ClientCertificates],
            error_mapper=get_client_certificates_error_mapper,
            request_options=request_options,
        )

    async def update_client_certificate(
        self,
        client_certificate_id: str,
        *,
        body: ClientcertificatesRequest | ClientcertificatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ClientCertificate, UpdateClientCertificateErrorBody]:
        """Changes information about an ClientCertificate resource.

        Args:
            client_certificate_id: The identifier of the ClientCertificate resource to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/clientcertificates/{clientCertificateId}"),
            path_params=[param[str]("clientCertificateId", client_certificate_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClientcertificatesRequest | ClientcertificatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ClientCertificate],
            error_mapper=update_client_certificate_error_mapper,
            request_options=request_options,
        )
