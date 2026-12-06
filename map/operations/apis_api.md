<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApisApi — operations

Accessor: `client.apis_api` · Source: `aws_api_gateway/apis/apis_api.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.apis_api.create_api

- **Route**: `POST /v2/apis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_api(*, body: V2ApisRequest | V2ApisRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateApiResponse`
- **Returns (raw)**: `ApiResult[CreateApiResponse, CreateApiErrorBody]`
- **Error**: `CreateApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisRequest` | `aws_api_gateway/models/v2_apis_request.py` |
| `V2ApisRequestDict` | `aws_api_gateway/models/v2_apis_request.py` |
| `CreateApiResponse` | `aws_api_gateway/models/create_api_response.py` |
| `CreateApiErrorBody` | `aws_api_gateway/errors/create_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.apis_api.delete_api

- **Route**: `DELETE /v2/apis/{ApiId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_api(api_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteApiErrorBody]`
- **Error**: `DeleteApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApiErrorBody` | `aws_api_gateway/errors/delete_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.apis_api.get_api

- **Route**: `GET /v2/apis/{ApiId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_api(api_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId`
- **Returns (parsed)**: `GetApiResponse`
- **Returns (raw)**: `ApiResult[GetApiResponse, GetApiErrorBody]`
- **Error**: `GetApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetApiResponse` | `aws_api_gateway/models/get_api_response.py` |
| `GetApiErrorBody` | `aws_api_gateway/errors/get_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.apis_api.get_apis

- **Route**: `GET /v2/apis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_apis(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetApisResponse`
- **Returns (raw)**: `ApiResult[GetApisResponse, GetApisErrorBody]`
- **Error**: `GetApisErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetApisResponse` | `aws_api_gateway/models/get_apis_response.py` |
| `GetApisErrorBody` | `aws_api_gateway/errors/get_apis_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.apis_api.import_api

- **Route**: `PUT /v2/apis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_api(*, basepath: str | None = None, fail_on_warnings: bool | None = None, body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `basepath` — query · `fail_on_warnings` — query `failOnWarnings` · `body` — JSON body
- **Returns (parsed)**: `ImportApiResponse`
- **Returns (raw)**: `ApiResult[ImportApiResponse, ImportApiErrorBody]`
- **Error**: `ImportApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisRequestWithBody` | `aws_api_gateway/models/v2_apis_request_with_body.py` |
| `V2ApisRequestWithBodyDict` | `aws_api_gateway/models/v2_apis_request_with_body.py` |
| `ImportApiResponse` | `aws_api_gateway/models/import_api_response.py` |
| `ImportApiErrorBody` | `aws_api_gateway/errors/import_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.apis_api.reimport_api

- **Route**: `PUT /v2/apis/{ApiId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reimport_api(api_id: str, *, basepath: str | None = None, fail_on_warnings: bool | None = None, body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `basepath` — query · `fail_on_warnings` — query `failOnWarnings` · `body` — JSON body
- **Returns (parsed)**: `ReimportApiResponse`
- **Returns (raw)**: `ApiResult[ReimportApiResponse, ReimportApiErrorBody]`
- **Error**: `ReimportApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisRequestWithBody` | `aws_api_gateway/models/v2_apis_request_with_body.py` |
| `V2ApisRequestWithBodyDict` | `aws_api_gateway/models/v2_apis_request_with_body.py` |
| `ReimportApiResponse` | `aws_api_gateway/models/reimport_api_response.py` |
| `ReimportApiErrorBody` | `aws_api_gateway/errors/reimport_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.apis_api.update_api

- **Route**: `PATCH /v2/apis/{ApiId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_api(api_id: str, *, body: V2ApisRequestUpdateApi | V2ApisRequestUpdateApiDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `body` — JSON body
- **Returns (parsed)**: `UpdateApiResponse`
- **Returns (raw)**: `ApiResult[UpdateApiResponse, UpdateApiErrorBody]`
- **Error**: `UpdateApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisRequestUpdateApi` | `aws_api_gateway/models/v2_apis_request_update_api.py` |
| `V2ApisRequestUpdateApiDict` | `aws_api_gateway/models/v2_apis_request_update_api.py` |
| `UpdateApiResponse` | `aws_api_gateway/models/update_api_response.py` |
| `UpdateApiErrorBody` | `aws_api_gateway/errors/update_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

