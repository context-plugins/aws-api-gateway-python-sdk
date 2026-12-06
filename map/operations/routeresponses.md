<!-- Generated file — do not edit; regenerated with the SDK. -->

# Routeresponses — operations

Accessor: `client.routeresponses` · Source: `aws_api_gateway/apis/routeresponses.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.routeresponses.create_route_response

- **Route**: `POST /v2/apis/{ApiId}/routes/{RouteId}/routeresponses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_route_response(api_id: str, route_id: str, *, body: V2ApisRoutesRouteresponsesRequest | V2ApisRoutesRouteresponsesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `route_id`
- **Params**: `api_id` — path `ApiId` · `route_id` — path `RouteId` · `body` — JSON body
- **Returns (parsed)**: `CreateRouteResponseResponse`
- **Returns (raw)**: `ApiResult[CreateRouteResponseResponse, CreateRouteResponseErrorBody]`
- **Error**: `CreateRouteResponseErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisRoutesRouteresponsesRequest` | `aws_api_gateway/models/v2_apis_routes_routeresponses_request.py` |
| `V2ApisRoutesRouteresponsesRequestDict` | `aws_api_gateway/models/v2_apis_routes_routeresponses_request.py` |
| `CreateRouteResponseResponse` | `aws_api_gateway/models/create_route_response_response.py` |
| `CreateRouteResponseErrorBody` | `aws_api_gateway/errors/create_route_response_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routeresponses.delete_route_response

- **Route**: `DELETE /v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_route_response(api_id: str, route_id: str, route_response_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `route_id`, `route_response_id`
- **Params**: `api_id` — path `ApiId` · `route_id` — path `RouteId` · `route_response_id` — path `RouteResponseId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRouteResponseErrorBody]`
- **Error**: `DeleteRouteResponseErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRouteResponseErrorBody` | `aws_api_gateway/errors/delete_route_response_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routeresponses.get_route_response

- **Route**: `GET /v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_route_response(api_id: str, route_id: str, route_response_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `route_id`, `route_response_id`
- **Params**: `api_id` — path `ApiId` · `route_id` — path `RouteId` · `route_response_id` — path `RouteResponseId`
- **Returns (parsed)**: `GetRouteResponseResponse`
- **Returns (raw)**: `ApiResult[GetRouteResponseResponse, GetRouteResponseErrorBody]`
- **Error**: `GetRouteResponseErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRouteResponseResponse` | `aws_api_gateway/models/get_route_response_response.py` |
| `GetRouteResponseErrorBody` | `aws_api_gateway/errors/get_route_response_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routeresponses.get_route_responses

- **Route**: `GET /v2/apis/{ApiId}/routes/{RouteId}/routeresponses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_route_responses(api_id: str, route_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `route_id`
- **Params**: `api_id` — path `ApiId` · `route_id` — path `RouteId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetRouteResponsesResponse`
- **Returns (raw)**: `ApiResult[GetRouteResponsesResponse, GetRouteResponsesErrorBody]`
- **Error**: `GetRouteResponsesErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRouteResponsesResponse` | `aws_api_gateway/models/get_route_responses_response.py` |
| `GetRouteResponsesErrorBody` | `aws_api_gateway/errors/get_route_responses_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routeresponses.update_route_response

- **Route**: `PATCH /v2/apis/{ApiId}/routes/{RouteId}/routeresponses/{RouteResponseId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_route_response(api_id: str, route_id: str, route_response_id: str, *, body: V2ApisRoutesRouteresponsesRouteResponseIdRequest | V2ApisRoutesRouteresponsesRouteResponseIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `route_id`, `route_response_id`
- **Params**: `api_id` — path `ApiId` · `route_id` — path `RouteId` · `route_response_id` — path `RouteResponseId` · `body` — JSON body
- **Returns (parsed)**: `UpdateRouteResponseResponse`
- **Returns (raw)**: `ApiResult[UpdateRouteResponseResponse, UpdateRouteResponseErrorBody]`
- **Error**: `UpdateRouteResponseErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisRoutesRouteresponsesRouteResponseIdRequest` | `aws_api_gateway/models/v2_apis_routes_routeresponses_route_response_id_request.py` |
| `V2ApisRoutesRouteresponsesRouteResponseIdRequestDict` | `aws_api_gateway/models/v2_apis_routes_routeresponses_route_response_id_request.py` |
| `UpdateRouteResponseResponse` | `aws_api_gateway/models/update_route_response_response.py` |
| `UpdateRouteResponseErrorBody` | `aws_api_gateway/errors/update_route_response_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

