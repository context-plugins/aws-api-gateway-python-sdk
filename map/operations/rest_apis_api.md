<!-- Generated file — do not edit; regenerated with the SDK. -->

# RestApisApi — operations

Accessor: `client.rest_apis_api` · Source: `aws_api_gateway/apis/rest_apis_api.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rest_apis_api.create_rest_api

- **Route**: `POST /restapis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_rest_api(*, body: RestapisRequest | RestapisRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RestApi`
- **Returns (raw)**: `ApiResult[RestApi, CreateRestApiErrorBody]`
- **Error**: `CreateRestApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisRequest` | `aws_api_gateway/models/restapis_request.py` |
| `RestapisRequestDict` | `aws_api_gateway/models/restapis_request.py` |
| `RestApi` | `aws_api_gateway/models/rest_api.py` |
| `CreateRestApiErrorBody` | `aws_api_gateway/errors/create_rest_api_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.rest_apis_api.delete_rest_api

- **Route**: `DELETE /restapis/{restApiId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_rest_api(rest_api_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRestApiErrorBody]`
- **Error**: `DeleteRestApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRestApiErrorBody` | `aws_api_gateway/errors/delete_rest_api_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.rest_apis_api.get_rest_api

- **Route**: `GET /restapis/{restApiId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_rest_api(rest_api_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId`
- **Returns (parsed)**: `RestApi`
- **Returns (raw)**: `ApiResult[RestApi, GetRestApiErrorBody]`
- **Error**: `GetRestApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestApi` | `aws_api_gateway/models/rest_api.py` |
| `GetRestApiErrorBody` | `aws_api_gateway/errors/get_rest_api_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.rest_apis_api.get_rest_apis

- **Route**: `GET /restapis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_rest_apis(*, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `position` — query · `limit` — query
- **Returns (parsed)**: `RestApis`
- **Returns (raw)**: `ApiResult[RestApis, GetRestApisErrorBody]`
- **Error**: `GetRestApisErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestApis` | `aws_api_gateway/models/rest_apis.py` |
| `GetRestApisErrorBody` | `aws_api_gateway/errors/get_rest_apis_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.rest_apis_api.import_rest_api

- **Route**: `POST /restapis?mode=import`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_rest_api(*, failonwarnings: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `failonwarnings` — query · `body` — JSON body
- **Returns (parsed)**: `RestApi`
- **Returns (raw)**: `ApiResult[RestApi, ImportRestApiErrorBody]`
- **Error**: `ImportRestApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestApi` | `aws_api_gateway/models/rest_api.py` |
| `ImportRestApiErrorBody` | `aws_api_gateway/errors/import_rest_api_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.rest_apis_api.put_rest_api

- **Route**: `PUT /restapis/{restApiId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_rest_api(rest_api_id: str, *, mode: ModeOrStr | None = None, failonwarnings: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `mode` — query · `failonwarnings` — query · `body` — JSON body
- **Returns (parsed)**: `RestApi`
- **Returns (raw)**: `ApiResult[RestApi, PutRestApiErrorBody]`
- **Error**: `PutRestApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModeOrStr` | `aws_api_gateway/models/enums/mode.py` |
| `RestApi` | `aws_api_gateway/models/rest_api.py` |
| `PutRestApiErrorBody` | `aws_api_gateway/errors/put_rest_api_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.rest_apis_api.update_rest_api

- **Route**: `PATCH /restapis/{restApiId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_rest_api(rest_api_id: str, *, body: RestapisRequestUpdateRestApi | RestapisRequestUpdateRestApiDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `body` — JSON body
- **Returns (parsed)**: `RestApi`
- **Returns (raw)**: `ApiResult[RestApi, UpdateRestApiErrorBody]`
- **Error**: `UpdateRestApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisRequestUpdateRestApi` | `aws_api_gateway/models/restapis_request_update_rest_api.py` |
| `RestapisRequestUpdateRestApiDict` | `aws_api_gateway/models/restapis_request_update_rest_api.py` |
| `RestApi` | `aws_api_gateway/models/rest_api.py` |
| `UpdateRestApiErrorBody` | `aws_api_gateway/errors/update_rest_api_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

