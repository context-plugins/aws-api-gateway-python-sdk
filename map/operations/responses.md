<!-- Generated file — do not edit; regenerated with the SDK. -->

# Responses — operations

Accessor: `client.responses` · Source: `aws_api_gateway/apis/responses.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.responses.delete_method_response

- **Route**: `DELETE /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_method_response(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`, `status_code`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `status_code` — path `statusCode`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteMethodResponseErrorBody]`
- **Error**: `DeleteMethodResponseErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMethodResponseErrorBody` | `aws_api_gateway/errors/delete_method_response_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.responses.get_method_response

- **Route**: `GET /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_method_response(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`, `status_code`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `status_code` — path `statusCode`
- **Returns (parsed)**: `MethodResponse`
- **Returns (raw)**: `ApiResult[MethodResponse, GetMethodResponseErrorBody]`
- **Error**: `GetMethodResponseErrorBody` — **Case A (typed)**
- **Error arms**: `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MethodResponse` | `aws_api_gateway/models/method_response.py` |
| `GetMethodResponseErrorBody` | `aws_api_gateway/errors/get_method_response_error.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.responses.put_method_response

- **Route**: `PUT /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_method_response(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, body: RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`, `status_code`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `status_code` — path `statusCode` · `body` — JSON body
- **Returns (parsed)**: `MethodResponse`
- **Returns (raw)**: `ApiResult[MethodResponse, PutMethodResponseErrorBody]`
- **Error**: `PutMethodResponseErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest` | `aws_api_gateway/models/restapis_resources_methods_http_method_responses_status_code_request.py` |
| `RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict` | `aws_api_gateway/models/restapis_resources_methods_http_method_responses_status_code_request.py` |
| `MethodResponse` | `aws_api_gateway/models/method_response.py` |
| `PutMethodResponseErrorBody` | `aws_api_gateway/errors/put_method_response_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.responses.update_method_response

- **Route**: `PATCH /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/responses/{statusCode}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_method_response(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, body: RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`, `status_code`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `status_code` — path `statusCode` · `body` — JSON body
- **Returns (parsed)**: `MethodResponse`
- **Returns (raw)**: `ApiResult[MethodResponse, UpdateMethodResponseErrorBody]`
- **Error**: `UpdateMethodResponseErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse` | `aws_api_gateway/models/restapis_resources_methods_http_method_responses_status_code_request_update_method_response.py` |
| `RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict` | `aws_api_gateway/models/restapis_resources_methods_http_method_responses_status_code_request_update_method_response.py` |
| `MethodResponse` | `aws_api_gateway/models/method_response.py` |
| `UpdateMethodResponseErrorBody` | `aws_api_gateway/errors/update_method_response_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

