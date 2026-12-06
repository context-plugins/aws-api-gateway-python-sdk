<!-- Generated file — do not edit; regenerated with the SDK. -->

# Cache — operations

Accessor: `client.cache` · Source: `aws_api_gateway/apis/cache.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cache.flush_stage_authorizers_cache

- **Route**: `DELETE /restapis/{restApiId}/stages/{stageName}/cache/authorizers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def flush_stage_authorizers_cache(rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `stage_name`
- **Params**: `rest_api_id` — path `restApiId` · `stage_name` — path `stageName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, FlushStageAuthorizersCacheErrorBody]`
- **Error**: `FlushStageAuthorizersCacheErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlushStageAuthorizersCacheErrorBody` | `aws_api_gateway/errors/flush_stage_authorizers_cache_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.cache.flush_stage_cache

- **Route**: `DELETE /restapis/{restApiId}/stages/{stageName}/cache/data`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def flush_stage_cache(rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `stage_name`
- **Params**: `rest_api_id` — path `restApiId` · `stage_name` — path `stageName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, FlushStageCacheErrorBody]`
- **Error**: `FlushStageCacheErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlushStageCacheErrorBody` | `aws_api_gateway/errors/flush_stage_cache_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.cache.reset_authorizers_cache

- **Route**: `DELETE /v2/apis/{ApiId}/stages/{StageName}/cache/authorizers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_authorizers_cache(api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `stage_name`
- **Params**: `api_id` — path `ApiId` · `stage_name` — path `StageName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, ResetAuthorizersCacheErrorBody]`
- **Error**: `ResetAuthorizersCacheErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResetAuthorizersCacheErrorBody` | `aws_api_gateway/errors/reset_authorizers_cache_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

