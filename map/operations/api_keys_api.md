<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApiKeysApi — operations

Accessor: `client.api_keys_api` · Source: `aws_api_gateway/apis/api_keys_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.api_keys_api.create_api_key

- **Route**: `POST /apikeys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_api_key(*, body: ApikeysRequest | ApikeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiKey`
- **Returns (raw)**: `ApiResult[ApiKey, CreateApiKeyErrorBody]`
- **Error**: `CreateApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApikeysRequest` | `aws_api_gateway/models/apikeys_request.py` |
| `ApikeysRequestDict` | `aws_api_gateway/models/apikeys_request.py` |
| `ApiKey` | `aws_api_gateway/models/api_key.py` |
| `CreateApiKeyErrorBody` | `aws_api_gateway/errors/create_api_key_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.api_keys_api.delete_api_key

- **Route**: `DELETE /apikeys/{apiKey}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_api_key(api_key: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_key`
- **Params**: `api_key` — path `apiKey`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteApiKeyErrorBody]`
- **Error**: `DeleteApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApiKeyErrorBody` | `aws_api_gateway/errors/delete_api_key_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.api_keys_api.get_api_key

- **Route**: `GET /apikeys/{apiKey}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_api_key(api_key: str, *, include_value: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_key`
- **Params**: `api_key` — path `apiKey` · `include_value` — query `includeValue`
- **Returns (parsed)**: `ApiKey`
- **Returns (raw)**: `ApiResult[ApiKey, GetApiKeyErrorBody]`
- **Error**: `GetApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiKey` | `aws_api_gateway/models/api_key.py` |
| `GetApiKeyErrorBody` | `aws_api_gateway/errors/get_api_key_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.api_keys_api.get_api_keys

- **Route**: `GET /apikeys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_api_keys(*, position: str | None = None, limit: int | None = None, name: str | None = None, customer_id: str | None = None, include_values: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `position` — query · `limit` — query · `name` — query · `customer_id` — query `customerId` · `include_values` — query `includeValues`
- **Returns (parsed)**: `ApiKeys`
- **Returns (raw)**: `ApiResult[ApiKeys, GetApiKeysErrorBody]`
- **Error**: `GetApiKeysErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiKeys` | `aws_api_gateway/models/api_keys.py` |
| `GetApiKeysErrorBody` | `aws_api_gateway/errors/get_api_keys_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.api_keys_api.import_api_keys

- **Route**: `POST /apikeys?mode=import`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_api_keys(format_: FormatOrStr, *, failonwarnings: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `format_`
- **Params**: `format_` — query `format` · `failonwarnings` — query · `body` — JSON body
- **Returns (parsed)**: `ApiKeyIds`
- **Returns (raw)**: `ApiResult[ApiKeyIds, ImportApiKeysErrorBody]`
- **Error**: `ImportApiKeysErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `aws_api_gateway/models/enums/format.py` |
| `ApiKeyIds` | `aws_api_gateway/models/api_key_ids.py` |
| `ImportApiKeysErrorBody` | `aws_api_gateway/errors/import_api_keys_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.api_keys_api.update_api_key

- **Route**: `PATCH /apikeys/{apiKey}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_api_key(api_key: str, *, body: ApikeysRequestUpdateApiKey | ApikeysRequestUpdateApiKeyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_key`
- **Params**: `api_key` — path `apiKey` · `body` — JSON body
- **Returns (parsed)**: `ApiKey`
- **Returns (raw)**: `ApiResult[ApiKey, UpdateApiKeyErrorBody]`
- **Error**: `UpdateApiKeyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApikeysRequestUpdateApiKey` | `aws_api_gateway/models/apikeys_request_update_api_key.py` |
| `ApikeysRequestUpdateApiKeyDict` | `aws_api_gateway/models/apikeys_request_update_api_key.py` |
| `ApiKey` | `aws_api_gateway/models/api_key.py` |
| `UpdateApiKeyErrorBody` | `aws_api_gateway/errors/update_api_key_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

