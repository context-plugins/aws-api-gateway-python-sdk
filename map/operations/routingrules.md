<!-- Generated file — do not edit; regenerated with the SDK. -->

# Routingrules — operations

Accessor: `client.routingrules` · Source: `aws_api_gateway/apis/routingrules.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.routingrules.create_routing_rule

- **Route**: `POST /v2/domainnames/{DomainName}/routingrules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_routing_rule(domain_name: str, *, domain_name_id: str | None = None, body: V2DomainnamesRoutingrulesRequest | V2DomainnamesRoutingrulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `domain_name_id` — query `domainNameId` · `body` — JSON body
- **Returns (parsed)**: `CreateRoutingRuleResponse`
- **Returns (raw)**: `ApiResult[CreateRoutingRuleResponse, CreateRoutingRuleErrorBody]`
- **Error**: `CreateRoutingRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainnamesRoutingrulesRequest` | `aws_api_gateway/models/v2_domainnames_routingrules_request.py` |
| `V2DomainnamesRoutingrulesRequestDict` | `aws_api_gateway/models/v2_domainnames_routingrules_request.py` |
| `CreateRoutingRuleResponse` | `aws_api_gateway/models/create_routing_rule_response.py` |
| `CreateRoutingRuleErrorBody` | `aws_api_gateway/errors/create_routing_rule_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routingrules.delete_routing_rule

- **Route**: `DELETE /v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_routing_rule(domain_name: str, routing_rule_id: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `routing_rule_id`
- **Params**: `domain_name` — path `DomainName` · `routing_rule_id` — path `RoutingRuleId` · `domain_name_id` — query `domainNameId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRoutingRuleErrorBody]`
- **Error**: `DeleteRoutingRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRoutingRuleErrorBody` | `aws_api_gateway/errors/delete_routing_rule_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routingrules.get_routing_rule

- **Route**: `GET /v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_routing_rule(domain_name: str, routing_rule_id: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `routing_rule_id`
- **Params**: `domain_name` — path `DomainName` · `routing_rule_id` — path `RoutingRuleId` · `domain_name_id` — query `domainNameId`
- **Returns (parsed)**: `GetRoutingRuleResponse`
- **Returns (raw)**: `ApiResult[GetRoutingRuleResponse, GetRoutingRuleErrorBody]`
- **Error**: `GetRoutingRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRoutingRuleResponse` | `aws_api_gateway/models/get_routing_rule_response.py` |
| `GetRoutingRuleErrorBody` | `aws_api_gateway/errors/get_routing_rule_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routingrules.list_routing_rules

- **Route**: `GET /v2/domainnames/{DomainName}/routingrules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_routing_rules(domain_name: str, *, domain_name_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `domain_name_id` — query `domainNameId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListRoutingRulesResponse`
- **Returns (raw)**: `ApiResult[ListRoutingRulesResponse, ListRoutingRulesErrorBody]`
- **Error**: `ListRoutingRulesErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRoutingRulesResponse` | `aws_api_gateway/models/list_routing_rules_response.py` |
| `ListRoutingRulesErrorBody` | `aws_api_gateway/errors/list_routing_rules_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routingrules.put_routing_rule

- **Route**: `PUT /v2/domainnames/{DomainName}/routingrules/{RoutingRuleId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_routing_rule(domain_name: str, routing_rule_id: str, *, domain_name_id: str | None = None, body: V2DomainnamesRoutingrulesRequestPutRoutingRule | V2DomainnamesRoutingrulesRequestPutRoutingRuleDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `routing_rule_id`
- **Params**: `domain_name` — path `DomainName` · `routing_rule_id` — path `RoutingRuleId` · `domain_name_id` — query `domainNameId` · `body` — JSON body
- **Returns (parsed)**: `PutRoutingRuleResponse`
- **Returns (raw)**: `ApiResult[PutRoutingRuleResponse, PutRoutingRuleErrorBody]`
- **Error**: `PutRoutingRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainnamesRoutingrulesRequestPutRoutingRule` | `aws_api_gateway/models/v2_domainnames_routingrules_request_put_routing_rule.py` |
| `V2DomainnamesRoutingrulesRequestPutRoutingRuleDict` | `aws_api_gateway/models/v2_domainnames_routingrules_request_put_routing_rule.py` |
| `PutRoutingRuleResponse` | `aws_api_gateway/models/put_routing_rule_response.py` |
| `PutRoutingRuleErrorBody` | `aws_api_gateway/errors/put_routing_rule_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

