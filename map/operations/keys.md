<!-- Generated file — do not edit; regenerated with the SDK. -->

# Keys — operations

Accessor: `client.keys` · Source: `aws_api_gateway/apis/keys.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.keys.create_usage_plan_key

- **Route**: `POST /usageplans/{usagePlanId}/keys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_usage_plan_key(usage_plan_id: str, *, body: UsageplansKeysRequest | UsageplansKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `usage_plan_id`
- **Params**: `usage_plan_id` — path `usagePlanId` · `body` — JSON body
- **Returns (parsed)**: `UsagePlanKey`
- **Returns (raw)**: `ApiResult[UsagePlanKey, CreateUsagePlanKeyErrorBody]`
- **Error**: `CreateUsagePlanKeyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageplansKeysRequest` | `aws_api_gateway/models/usageplans_keys_request.py` |
| `UsageplansKeysRequestDict` | `aws_api_gateway/models/usageplans_keys_request.py` |
| `UsagePlanKey` | `aws_api_gateway/models/usage_plan_key.py` |
| `CreateUsagePlanKeyErrorBody` | `aws_api_gateway/errors/create_usage_plan_key_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.keys.delete_usage_plan_key

- **Route**: `DELETE /usageplans/{usagePlanId}/keys/{keyId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_usage_plan_key(usage_plan_id: str, key_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `usage_plan_id`, `key_id`
- **Params**: `usage_plan_id` — path `usagePlanId` · `key_id` — path `keyId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteUsagePlanKeyErrorBody]`
- **Error**: `DeleteUsagePlanKeyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteUsagePlanKeyErrorBody` | `aws_api_gateway/errors/delete_usage_plan_key_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.keys.get_usage_plan_key

- **Route**: `GET /usageplans/{usagePlanId}/keys/{keyId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_usage_plan_key(usage_plan_id: str, key_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `usage_plan_id`, `key_id`
- **Params**: `usage_plan_id` — path `usagePlanId` · `key_id` — path `keyId`
- **Returns (parsed)**: `UsagePlanKey`
- **Returns (raw)**: `ApiResult[UsagePlanKey, GetUsagePlanKeyErrorBody]`
- **Error**: `GetUsagePlanKeyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsagePlanKey` | `aws_api_gateway/models/usage_plan_key.py` |
| `GetUsagePlanKeyErrorBody` | `aws_api_gateway/errors/get_usage_plan_key_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.keys.get_usage_plan_keys

- **Route**: `GET /usageplans/{usagePlanId}/keys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_usage_plan_keys(usage_plan_id: str, *, position: str | None = None, limit: int | None = None, name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `usage_plan_id`
- **Params**: `usage_plan_id` — path `usagePlanId` · `position` — query · `limit` — query · `name` — query
- **Returns (parsed)**: `UsagePlanKeys`
- **Returns (raw)**: `ApiResult[UsagePlanKeys, GetUsagePlanKeysErrorBody]`
- **Error**: `GetUsagePlanKeysErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsagePlanKeys` | `aws_api_gateway/models/usage_plan_keys.py` |
| `GetUsagePlanKeysErrorBody` | `aws_api_gateway/errors/get_usage_plan_keys_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

