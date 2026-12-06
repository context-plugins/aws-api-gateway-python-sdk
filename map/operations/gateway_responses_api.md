<!-- Generated file — do not edit; regenerated with the SDK. -->

# GatewayResponsesApi — operations

Accessor: `client.gateway_responses_api` · Source: `aws_api_gateway/apis/gateway_responses_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.gateway_responses_api.delete_gateway_response

- **Route**: `DELETE /restapis/{restApiId}/gatewayresponses/{responseType}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_gateway_response(rest_api_id: str, response_type: ResponseTypeVariantUcpdqjOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `response_type`
- **Params**: `rest_api_id` — path `restApiId` · `response_type` — path `responseType`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteGatewayResponseErrorBody]`
- **Error**: `DeleteGatewayResponseErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResponseTypeVariantUcpdqjOrStr` | `aws_api_gateway/models/enums/response_type_variant_ucpdqj.py` |
| `DeleteGatewayResponseErrorBody` | `aws_api_gateway/errors/delete_gateway_response_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.gateway_responses_api.get_gateway_response

- **Route**: `GET /restapis/{restApiId}/gatewayresponses/{responseType}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_gateway_response(rest_api_id: str, response_type: ResponseTypeVariantUcpdqjOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `response_type`
- **Params**: `rest_api_id` — path `restApiId` · `response_type` — path `responseType`
- **Returns (parsed)**: `GatewayResponse`
- **Returns (raw)**: `ApiResult[GatewayResponse, GetGatewayResponseErrorBody]`
- **Error**: `GetGatewayResponseErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResponseTypeVariantUcpdqjOrStr` | `aws_api_gateway/models/enums/response_type_variant_ucpdqj.py` |
| `GatewayResponse` | `aws_api_gateway/models/gateway_response.py` |
| `GetGatewayResponseErrorBody` | `aws_api_gateway/errors/get_gateway_response_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.gateway_responses_api.get_gateway_responses

- **Route**: `GET /restapis/{restApiId}/gatewayresponses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_gateway_responses(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `position` — query · `limit` — query
- **Returns (parsed)**: `GatewayResponses`
- **Returns (raw)**: `ApiResult[GatewayResponses, GetGatewayResponsesErrorBody]`
- **Error**: `GetGatewayResponsesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewayResponses` | `aws_api_gateway/models/gateway_responses.py` |
| `GetGatewayResponsesErrorBody` | `aws_api_gateway/errors/get_gateway_responses_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.gateway_responses_api.put_gateway_response

- **Route**: `PUT /restapis/{restApiId}/gatewayresponses/{responseType}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_gateway_response(rest_api_id: str, response_type: ResponseTypeVariantUcpdqjOrStr, *, body: RestapisGatewayresponsesRequest | RestapisGatewayresponsesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `response_type`
- **Params**: `rest_api_id` — path `restApiId` · `response_type` — path `responseType` · `body` — JSON body
- **Returns (parsed)**: `GatewayResponse`
- **Returns (raw)**: `ApiResult[GatewayResponse, PutGatewayResponseErrorBody]`
- **Error**: `PutGatewayResponseErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResponseTypeVariantUcpdqjOrStr` | `aws_api_gateway/models/enums/response_type_variant_ucpdqj.py` |
| `RestapisGatewayresponsesRequest` | `aws_api_gateway/models/restapis_gatewayresponses_request.py` |
| `RestapisGatewayresponsesRequestDict` | `aws_api_gateway/models/restapis_gatewayresponses_request.py` |
| `GatewayResponse` | `aws_api_gateway/models/gateway_response.py` |
| `PutGatewayResponseErrorBody` | `aws_api_gateway/errors/put_gateway_response_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.gateway_responses_api.update_gateway_response

- **Route**: `PATCH /restapis/{restApiId}/gatewayresponses/{responseType}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_gateway_response(rest_api_id: str, response_type: ResponseTypeVariantUcpdqjOrStr, *, body: RestapisGatewayresponsesRequestUpdateGatewayResponse | RestapisGatewayresponsesRequestUpdateGatewayResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `response_type`
- **Params**: `rest_api_id` — path `restApiId` · `response_type` — path `responseType` · `body` — JSON body
- **Returns (parsed)**: `GatewayResponse`
- **Returns (raw)**: `ApiResult[GatewayResponse, UpdateGatewayResponseErrorBody]`
- **Error**: `UpdateGatewayResponseErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResponseTypeVariantUcpdqjOrStr` | `aws_api_gateway/models/enums/response_type_variant_ucpdqj.py` |
| `RestapisGatewayresponsesRequestUpdateGatewayResponse` | `aws_api_gateway/models/restapis_gatewayresponses_request_update_gateway_response.py` |
| `RestapisGatewayresponsesRequestUpdateGatewayResponseDict` | `aws_api_gateway/models/restapis_gatewayresponses_request_update_gateway_response.py` |
| `GatewayResponse` | `aws_api_gateway/models/gateway_response.py` |
| `UpdateGatewayResponseErrorBody` | `aws_api_gateway/errors/update_gateway_response_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

