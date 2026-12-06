<!-- Generated file — do not edit; regenerated with the SDK. -->

# Methods — operations

Accessor: `client.methods` · Source: `aws_api_gateway/apis/methods.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.methods.delete_method

- **Route**: `DELETE /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_method(rest_api_id: str, resource_id: str, http_method: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteMethodErrorBody]`
- **Error**: `DeleteMethodErrorBody` — **Case A (typed)**
- **Error arms**: `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMethodErrorBody` | `aws_api_gateway/errors/delete_method_error.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.methods.get_method

- **Route**: `GET /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_method(rest_api_id: str, resource_id: str, http_method: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod`
- **Returns (parsed)**: `Method`
- **Returns (raw)**: `ApiResult[Method, GetMethodErrorBody]`
- **Error**: `GetMethodErrorBody` — **Case A (typed)**
- **Error arms**: `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Method` | `aws_api_gateway/models/method.py` |
| `GetMethodErrorBody` | `aws_api_gateway/errors/get_method_error.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.methods.put_method

- **Route**: `PUT /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_method(rest_api_id: str, resource_id: str, http_method: str, *, body: RestapisResourcesMethodsHttpMethodRequest | RestapisResourcesMethodsHttpMethodRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `body` — JSON body
- **Returns (parsed)**: `Method`
- **Returns (raw)**: `ApiResult[Method, PutMethodErrorBody]`
- **Error**: `PutMethodErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesMethodsHttpMethodRequest` | `aws_api_gateway/models/restapis_resources_methods_http_method_request.py` |
| `RestapisResourcesMethodsHttpMethodRequestDict` | `aws_api_gateway/models/restapis_resources_methods_http_method_request.py` |
| `Method` | `aws_api_gateway/models/method.py` |
| `PutMethodErrorBody` | `aws_api_gateway/errors/put_method_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.methods.test_invoke_method

- **Route**: `POST /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def test_invoke_method(rest_api_id: str, resource_id: str, http_method: str, *, body: RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod | RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `body` — JSON body
- **Returns (parsed)**: `TestInvokeMethodResponse`
- **Returns (raw)**: `ApiResult[TestInvokeMethodResponse, TestInvokeMethodErrorBody]`
- **Error**: `TestInvokeMethodErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod` | `aws_api_gateway/models/restapis_resources_methods_http_method_request_test_invoke_method.py` |
| `RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict` | `aws_api_gateway/models/restapis_resources_methods_http_method_request_test_invoke_method.py` |
| `TestInvokeMethodResponse` | `aws_api_gateway/models/test_invoke_method_response.py` |
| `TestInvokeMethodErrorBody` | `aws_api_gateway/errors/test_invoke_method_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.methods.update_method

- **Route**: `PATCH /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_method(rest_api_id: str, resource_id: str, http_method: str, *, body: RestapisResourcesMethodsHttpMethodRequestUpdateMethod | RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `body` — JSON body
- **Returns (parsed)**: `Method`
- **Returns (raw)**: `ApiResult[Method, UpdateMethodErrorBody]`
- **Error**: `UpdateMethodErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesMethodsHttpMethodRequestUpdateMethod` | `aws_api_gateway/models/restapis_resources_methods_http_method_request_update_method.py` |
| `RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict` | `aws_api_gateway/models/restapis_resources_methods_http_method_request_update_method.py` |
| `Method` | `aws_api_gateway/models/method.py` |
| `UpdateMethodErrorBody` | `aws_api_gateway/errors/update_method_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

