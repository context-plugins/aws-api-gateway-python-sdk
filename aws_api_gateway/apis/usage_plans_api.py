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
from ..errors.create_usage_plan_error import CreateUsagePlanErrorBody, create_usage_plan_error_mapper
from ..errors.delete_usage_plan_error import DeleteUsagePlanErrorBody, delete_usage_plan_error_mapper
from ..errors.get_usage_plan_error import GetUsagePlanErrorBody, get_usage_plan_error_mapper
from ..errors.get_usage_plans_error import GetUsagePlansErrorBody, get_usage_plans_error_mapper
from ..errors.update_usage_plan_error import UpdateUsagePlanErrorBody, update_usage_plan_error_mapper
from ..models.usage_plan import UsagePlan
from ..models.usage_plans import UsagePlans
from ..models.usageplans_request import UsageplansRequest, UsageplansRequestDict
from ..models.usageplans_request_update_usage_plan import (
    UsageplansRequestUpdateUsagePlan,
    UsageplansRequestUpdateUsagePlanDict,
)
from ..server.server import Server


class UsagePlansApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UsagePlansApiWithRawResponse(client, server, auth)

    def create_usage_plan(
        self,
        *,
        body: UsageplansRequest | UsageplansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsagePlan:
        """Creates a usage plan with the throttle and quota limits, as well as the associated API stages, specified in
        the payload.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.create_usage_plan(body=body, request_options=request_options))

    def delete_usage_plan(self, usage_plan_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a usage plan of a given plan Id.

        Args:
            usage_plan_id: The Id of the to-be-deleted usage plan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_usage_plan(usage_plan_id, request_options=request_options))

    def get_usage_plan(self, usage_plan_id: str, *, request_options: RequestOptionsOrDict | None = None) -> UsagePlan:
        """Gets a usage plan of a given plan identifier.

        Args:
            usage_plan_id: The identifier of the UsagePlan resource to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.get_usage_plan(usage_plan_id, request_options=request_options))

    def get_usage_plans(
        self,
        *,
        position: str | None = None,
        key_id: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsagePlans:
        """Gets all the usage plans of the caller's account.

        Args:
            position: The current pagination position in the paged result set.
            key_id: The identifier of the API key associated with the usage plans.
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
            self._with_raw_response.get_usage_plans(
                position=position, key_id=key_id, limit=limit, request_options=request_options
            ),
        )

    def update_usage_plan(
        self,
        usage_plan_id: str,
        *,
        body: UsageplansRequestUpdateUsagePlan | UsageplansRequestUpdateUsagePlanDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsagePlan:
        """Updates a usage plan of a given plan Id.

        Args:
            usage_plan_id: The Id of the to-be-updated usage plan.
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
            self._with_raw_response.update_usage_plan(usage_plan_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> UsagePlansApiWithRawResponse:
        return self._with_raw_response


class AsyncUsagePlansApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUsagePlansApiWithRawResponse(client, server, auth)

    async def create_usage_plan(
        self,
        *,
        body: UsageplansRequest | UsageplansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsagePlan:
        """Creates a usage plan with the throttle and quota limits, as well as the associated API stages, specified in
        the payload.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(await self._with_raw_response.create_usage_plan(body=body, request_options=request_options))

    async def delete_usage_plan(
        self, usage_plan_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a usage plan of a given plan Id.

        Args:
            usage_plan_id: The Id of the to-be-deleted usage plan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.delete_usage_plan(usage_plan_id, request_options=request_options))

    async def get_usage_plan(
        self, usage_plan_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsagePlan:
        """Gets a usage plan of a given plan identifier.

        Args:
            usage_plan_id: The identifier of the UsagePlan resource to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_usage_plan(usage_plan_id, request_options=request_options))

    async def get_usage_plans(
        self,
        *,
        position: str | None = None,
        key_id: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsagePlans:
        """Gets all the usage plans of the caller's account.

        Args:
            position: The current pagination position in the paged result set.
            key_id: The identifier of the API key associated with the usage plans.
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
            await self._with_raw_response.get_usage_plans(
                position=position, key_id=key_id, limit=limit, request_options=request_options
            ),
        )

    async def update_usage_plan(
        self,
        usage_plan_id: str,
        *,
        body: UsageplansRequestUpdateUsagePlan | UsageplansRequestUpdateUsagePlanDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsagePlan:
        """Updates a usage plan of a given plan Id.

        Args:
            usage_plan_id: The Id of the to-be-updated usage plan.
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
            await self._with_raw_response.update_usage_plan(usage_plan_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUsagePlansApiWithRawResponse:
        return self._with_raw_response


class UsagePlansApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_usage_plan(
        self,
        *,
        body: UsageplansRequest | UsageplansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsagePlan, CreateUsagePlanErrorBody]:
        """Creates a usage plan with the throttle and quota limits, as well as the associated API stages, specified in
        the payload.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/usageplans"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageplansRequest | UsageplansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UsagePlan],
            error_mapper=create_usage_plan_error_mapper,
            request_options=request_options,
        )

    def delete_usage_plan(
        self, usage_plan_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteUsagePlanErrorBody]:
        """Deletes a usage plan of a given plan Id.

        Args:
            usage_plan_id: The Id of the to-be-deleted usage plan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/usageplans/{usagePlanId}"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_usage_plan_error_mapper,
            request_options=request_options,
        )

    def get_usage_plan(
        self, usage_plan_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsagePlan, GetUsagePlanErrorBody]:
        """Gets a usage plan of a given plan identifier.

        Args:
            usage_plan_id: The identifier of the UsagePlan resource to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usageplans/{usagePlanId}"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UsagePlan],
            error_mapper=get_usage_plan_error_mapper,
            request_options=request_options,
        )

    def get_usage_plans(
        self,
        *,
        position: str | None = None,
        key_id: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsagePlans, GetUsagePlansErrorBody]:
        """Gets all the usage plans of the caller's account.

        Args:
            position: The current pagination position in the paged result set.
            key_id: The identifier of the API key associated with the usage plans.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usageplans"),
            query_params=[
                param[str | None]("position", position),
                param[str | None]("keyId", key_id),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UsagePlans],
            error_mapper=get_usage_plans_error_mapper,
            request_options=request_options,
        )

    def update_usage_plan(
        self,
        usage_plan_id: str,
        *,
        body: UsageplansRequestUpdateUsagePlan | UsageplansRequestUpdateUsagePlanDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsagePlan, UpdateUsagePlanErrorBody]:
        """Updates a usage plan of a given plan Id.

        Args:
            usage_plan_id: The Id of the to-be-updated usage plan.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/usageplans/{usagePlanId}"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageplansRequestUpdateUsagePlan | UsageplansRequestUpdateUsagePlanDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UsagePlan],
            error_mapper=update_usage_plan_error_mapper,
            request_options=request_options,
        )


class AsyncUsagePlansApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_usage_plan(
        self,
        *,
        body: UsageplansRequest | UsageplansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsagePlan, CreateUsagePlanErrorBody]:
        """Creates a usage plan with the throttle and quota limits, as well as the associated API stages, specified in
        the payload.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/usageplans"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageplansRequest | UsageplansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UsagePlan],
            error_mapper=create_usage_plan_error_mapper,
            request_options=request_options,
        )

    async def delete_usage_plan(
        self, usage_plan_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteUsagePlanErrorBody]:
        """Deletes a usage plan of a given plan Id.

        Args:
            usage_plan_id: The Id of the to-be-deleted usage plan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/usageplans/{usagePlanId}"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_usage_plan_error_mapper,
            request_options=request_options,
        )

    async def get_usage_plan(
        self, usage_plan_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsagePlan, GetUsagePlanErrorBody]:
        """Gets a usage plan of a given plan identifier.

        Args:
            usage_plan_id: The identifier of the UsagePlan resource to be retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usageplans/{usagePlanId}"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UsagePlan],
            error_mapper=get_usage_plan_error_mapper,
            request_options=request_options,
        )

    async def get_usage_plans(
        self,
        *,
        position: str | None = None,
        key_id: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsagePlans, GetUsagePlansErrorBody]:
        """Gets all the usage plans of the caller's account.

        Args:
            position: The current pagination position in the paged result set.
            key_id: The identifier of the API key associated with the usage plans.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usageplans"),
            query_params=[
                param[str | None]("position", position),
                param[str | None]("keyId", key_id),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UsagePlans],
            error_mapper=get_usage_plans_error_mapper,
            request_options=request_options,
        )

    async def update_usage_plan(
        self,
        usage_plan_id: str,
        *,
        body: UsageplansRequestUpdateUsagePlan | UsageplansRequestUpdateUsagePlanDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsagePlan, UpdateUsagePlanErrorBody]:
        """Updates a usage plan of a given plan Id.

        Args:
            usage_plan_id: The Id of the to-be-updated usage plan.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/usageplans/{usagePlanId}"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageplansRequestUpdateUsagePlan | UsageplansRequestUpdateUsagePlanDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UsagePlan],
            error_mapper=update_usage_plan_error_mapper,
            request_options=request_options,
        )
