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
from ..errors.create_routing_rule_error import CreateRoutingRuleErrorBody, create_routing_rule_error_mapper
from ..errors.delete_routing_rule_error import DeleteRoutingRuleErrorBody, delete_routing_rule_error_mapper
from ..errors.get_routing_rule_error import GetRoutingRuleErrorBody, get_routing_rule_error_mapper
from ..errors.list_routing_rules_error import ListRoutingRulesErrorBody, list_routing_rules_error_mapper
from ..errors.put_routing_rule_error import PutRoutingRuleErrorBody, put_routing_rule_error_mapper
from ..models.create_routing_rule_response import CreateRoutingRuleResponse
from ..models.get_routing_rule_response import GetRoutingRuleResponse
from ..models.list_routing_rules_response import ListRoutingRulesResponse
from ..models.put_routing_rule_response import PutRoutingRuleResponse
from ..models.v2_domainnames_routingrules_request import (
    V2DomainnamesRoutingrulesRequest,
    V2DomainnamesRoutingrulesRequestDict,
)
from ..models.v2_domainnames_routingrules_request_put_routing_rule import (
    V2DomainnamesRoutingrulesRequestPutRoutingRule,
    V2DomainnamesRoutingrulesRequestPutRoutingRuleDict,
)
from ..server.server import Server


class Routingrules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RoutingrulesWithRawResponse(client, server, auth)

    def create_routing_rule(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: V2DomainnamesRoutingrulesRequest | V2DomainnamesRoutingrulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRoutingRuleResponse:
        """Creates a RoutingRule.

        Args:
            domain_name: The domain name.
            domain_name_id: The domain name ID.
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
            self._with_raw_response.create_routing_rule(
                domain_name, domain_name_id=domain_name_id, body=body, request_options=request_options
            ),
        )

    def delete_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_routing_rule(
                domain_name, routing_rule_id, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    def get_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRoutingRuleResponse:
        """Gets a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_routing_rule(
                domain_name, routing_rule_id, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    def list_routing_rules(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRoutingRulesResponse:
        """Lists routing rules.

        Args:
            domain_name: The domain name.
            domain_name_id: The domain name ID.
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
            self._with_raw_response.list_routing_rules(
                domain_name,
                domain_name_id=domain_name_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def put_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        body: (
            V2DomainnamesRoutingrulesRequestPutRoutingRule | V2DomainnamesRoutingrulesRequestPutRoutingRuleDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutRoutingRuleResponse:
        """Updates a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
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
            self._with_raw_response.put_routing_rule(
                domain_name, routing_rule_id, domain_name_id=domain_name_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RoutingrulesWithRawResponse:
        return self._with_raw_response


class AsyncRoutingrules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRoutingrulesWithRawResponse(client, server, auth)

    async def create_routing_rule(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: V2DomainnamesRoutingrulesRequest | V2DomainnamesRoutingrulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRoutingRuleResponse:
        """Creates a RoutingRule.

        Args:
            domain_name: The domain name.
            domain_name_id: The domain name ID.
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
            await self._with_raw_response.create_routing_rule(
                domain_name, domain_name_id=domain_name_id, body=body, request_options=request_options
            ),
        )

    async def delete_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_routing_rule(
                domain_name, routing_rule_id, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    async def get_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRoutingRuleResponse:
        """Gets a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_routing_rule(
                domain_name, routing_rule_id, domain_name_id=domain_name_id, request_options=request_options
            ),
        )

    async def list_routing_rules(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRoutingRulesResponse:
        """Lists routing rules.

        Args:
            domain_name: The domain name.
            domain_name_id: The domain name ID.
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
            await self._with_raw_response.list_routing_rules(
                domain_name,
                domain_name_id=domain_name_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def put_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        body: (
            V2DomainnamesRoutingrulesRequestPutRoutingRule | V2DomainnamesRoutingrulesRequestPutRoutingRuleDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutRoutingRuleResponse:
        """Updates a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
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
            await self._with_raw_response.put_routing_rule(
                domain_name, routing_rule_id, domain_name_id=domain_name_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRoutingrulesWithRawResponse:
        return self._with_raw_response


class RoutingrulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_routing_rule(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: V2DomainnamesRoutingrulesRequest | V2DomainnamesRoutingrulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRoutingRuleResponse, CreateRoutingRuleErrorBody]:
        """Creates a RoutingRule.

        Args:
            domain_name: The domain name.
            domain_name_id: The domain name ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domainnames/{DomainName}/routingrules"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainnamesRoutingrulesRequest | V2DomainnamesRoutingrulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRoutingRuleResponse],
            error_mapper=create_routing_rule_error_mapper,
            request_options=request_options,
        )

    def delete_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteRoutingRuleErrorBody]:
        """Deletes a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RoutingRuleId", routing_rule_id)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_routing_rule_error_mapper,
            request_options=request_options,
        )

    def get_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRoutingRuleResponse, GetRoutingRuleErrorBody]:
        """Gets a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RoutingRuleId", routing_rule_id)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRoutingRuleResponse],
            error_mapper=get_routing_rule_error_mapper,
            request_options=request_options,
        )

    def list_routing_rules(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRoutingRulesResponse, ListRoutingRulesErrorBody]:
        """Lists routing rules.

        Args:
            domain_name: The domain name.
            domain_name_id: The domain name ID.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domainnames/{DomainName}/routingrules"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[
                param[str | None]("domainNameId", domain_name_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRoutingRulesResponse],
            error_mapper=list_routing_rules_error_mapper,
            request_options=request_options,
        )

    def put_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        body: (
            V2DomainnamesRoutingrulesRequestPutRoutingRule | V2DomainnamesRoutingrulesRequestPutRoutingRuleDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutRoutingRuleResponse, PutRoutingRuleErrorBody]:
        """Updates a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RoutingRuleId", routing_rule_id)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainnamesRoutingrulesRequestPutRoutingRule
                    | V2DomainnamesRoutingrulesRequestPutRoutingRuleDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutRoutingRuleResponse],
            error_mapper=put_routing_rule_error_mapper,
            request_options=request_options,
        )


class AsyncRoutingrulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_routing_rule(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        body: V2DomainnamesRoutingrulesRequest | V2DomainnamesRoutingrulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRoutingRuleResponse, CreateRoutingRuleErrorBody]:
        """Creates a RoutingRule.

        Args:
            domain_name: The domain name.
            domain_name_id: The domain name ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/domainnames/{DomainName}/routingrules"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2DomainnamesRoutingrulesRequest | V2DomainnamesRoutingrulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRoutingRuleResponse],
            error_mapper=create_routing_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteRoutingRuleErrorBody]:
        """Deletes a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RoutingRuleId", routing_rule_id)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_routing_rule_error_mapper,
            request_options=request_options,
        )

    async def get_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRoutingRuleResponse, GetRoutingRuleErrorBody]:
        """Gets a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RoutingRuleId", routing_rule_id)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRoutingRuleResponse],
            error_mapper=get_routing_rule_error_mapper,
            request_options=request_options,
        )

    async def list_routing_rules(
        self,
        domain_name: str,
        *,
        domain_name_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRoutingRulesResponse, ListRoutingRulesErrorBody]:
        """Lists routing rules.

        Args:
            domain_name: The domain name.
            domain_name_id: The domain name ID.
            max_results: The maximum number of elements to be returned for this resource.
            next_token: The next page of elements from this collection. Not valid for the last element of the
                collection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/domainnames/{DomainName}/routingrules"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[
                param[str | None]("domainNameId", domain_name_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRoutingRulesResponse],
            error_mapper=list_routing_rules_error_mapper,
            request_options=request_options,
        )

    async def put_routing_rule(
        self,
        domain_name: str,
        routing_rule_id: str,
        *,
        domain_name_id: str | None = None,
        body: (
            V2DomainnamesRoutingrulesRequestPutRoutingRule | V2DomainnamesRoutingrulesRequestPutRoutingRuleDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutRoutingRuleResponse, PutRoutingRuleErrorBody]:
        """Updates a routing rule.

        Args:
            domain_name: The domain name.
            routing_rule_id: The routing rule ID.
            domain_name_id: The domain name ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("RoutingRuleId", routing_rule_id)],
            query_params=[param[str | None]("domainNameId", domain_name_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    V2DomainnamesRoutingrulesRequestPutRoutingRule
                    | V2DomainnamesRoutingrulesRequestPutRoutingRuleDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutRoutingRuleResponse],
            error_mapper=put_routing_rule_error_mapper,
            request_options=request_options,
        )
