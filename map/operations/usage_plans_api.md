<!-- Generated file — do not edit; regenerated with the SDK. -->

# UsagePlansApi — operations

Accessor: `client.usage_plans_api` · Source: `aws_api_gateway/apis/usage_plans_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.usage_plans_api.create_usage_plan

- **Route**: `POST /usageplans`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_usage_plan(*, body: UsageplansRequest | UsageplansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UsagePlan`
- **Returns (raw)**: `ApiResult[UsagePlan, CreateUsagePlanErrorBody]`
- **Error**: `CreateUsagePlanErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageplansRequest` | `aws_api_gateway/models/usageplans_request.py` |
| `UsageplansRequestDict` | `aws_api_gateway/models/usageplans_request.py` |
| `UsagePlan` | `aws_api_gateway/models/usage_plan.py` |
| `CreateUsagePlanErrorBody` | `aws_api_gateway/errors/create_usage_plan_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.usage_plans_api.delete_usage_plan

- **Route**: `DELETE /usageplans/{usagePlanId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_usage_plan(usage_plan_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `usage_plan_id`
- **Params**: `usage_plan_id` — path `usagePlanId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteUsagePlanErrorBody]`
- **Error**: `DeleteUsagePlanErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteUsagePlanErrorBody` | `aws_api_gateway/errors/delete_usage_plan_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.usage_plans_api.get_usage_plan

- **Route**: `GET /usageplans/{usagePlanId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_usage_plan(usage_plan_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `usage_plan_id`
- **Params**: `usage_plan_id` — path `usagePlanId`
- **Returns (parsed)**: `UsagePlan`
- **Returns (raw)**: `ApiResult[UsagePlan, GetUsagePlanErrorBody]`
- **Error**: `GetUsagePlanErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsagePlan` | `aws_api_gateway/models/usage_plan.py` |
| `GetUsagePlanErrorBody` | `aws_api_gateway/errors/get_usage_plan_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.usage_plans_api.get_usage_plans

- **Route**: `GET /usageplans`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_usage_plans(*, position: str | None = None, key_id: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `position` — query · `key_id` — query `keyId` · `limit` — query
- **Returns (parsed)**: `UsagePlans`
- **Returns (raw)**: `ApiResult[UsagePlans, GetUsagePlansErrorBody]`
- **Error**: `GetUsagePlansErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsagePlans` | `aws_api_gateway/models/usage_plans.py` |
| `GetUsagePlansErrorBody` | `aws_api_gateway/errors/get_usage_plans_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.usage_plans_api.update_usage_plan

- **Route**: `PATCH /usageplans/{usagePlanId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_usage_plan(usage_plan_id: str, *, body: UsageplansRequestUpdateUsagePlan | UsageplansRequestUpdateUsagePlanDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `usage_plan_id`
- **Params**: `usage_plan_id` — path `usagePlanId` · `body` — JSON body
- **Returns (parsed)**: `UsagePlan`
- **Returns (raw)**: `ApiResult[UsagePlan, UpdateUsagePlanErrorBody]`
- **Error**: `UpdateUsagePlanErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageplansRequestUpdateUsagePlan` | `aws_api_gateway/models/usageplans_request_update_usage_plan.py` |
| `UsageplansRequestUpdateUsagePlanDict` | `aws_api_gateway/models/usageplans_request_update_usage_plan.py` |
| `UsagePlan` | `aws_api_gateway/models/usage_plan.py` |
| `UpdateUsagePlanErrorBody` | `aws_api_gateway/errors/update_usage_plan_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

