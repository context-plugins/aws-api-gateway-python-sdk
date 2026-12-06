<!-- Generated file — do not edit; regenerated with the SDK. -->

# Routes — operations

Accessor: `client.routes` · Source: `aws_api_gateway/apis/routes.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.routes.create_route

- **Route**: `POST /v2/apis/{ApiId}/routes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_route(api_id: str, *, body: V2ApisRoutesRequest | V2ApisRoutesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `body` — JSON body
- **Returns (parsed)**: `CreateRouteResult`
- **Returns (raw)**: `ApiResult[CreateRouteResult, CreateRouteErrorBody]`
- **Error**: `CreateRouteErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisRoutesRequest` | `aws_api_gateway/models/v2_apis_routes_request.py` |
| `V2ApisRoutesRequestDict` | `aws_api_gateway/models/v2_apis_routes_request.py` |
| `CreateRouteResult` | `aws_api_gateway/models/create_route_result.py` |
| `CreateRouteErrorBody` | `aws_api_gateway/errors/create_route_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routes.delete_route

- **Route**: `DELETE /v2/apis/{ApiId}/routes/{RouteId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_route(api_id: str, route_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `route_id`
- **Params**: `api_id` — path `ApiId` · `route_id` — path `RouteId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRouteErrorBody]`
- **Error**: `DeleteRouteErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRouteErrorBody` | `aws_api_gateway/errors/delete_route_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routes.get_route

- **Route**: `GET /v2/apis/{ApiId}/routes/{RouteId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_route(api_id: str, route_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `route_id`
- **Params**: `api_id` — path `ApiId` · `route_id` — path `RouteId`
- **Returns (parsed)**: `GetRouteResult`
- **Returns (raw)**: `ApiResult[GetRouteResult, GetRouteErrorBody]`
- **Error**: `GetRouteErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRouteResult` | `aws_api_gateway/models/get_route_result.py` |
| `GetRouteErrorBody` | `aws_api_gateway/errors/get_route_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routes.get_routes

- **Route**: `GET /v2/apis/{ApiId}/routes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_routes(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetRoutesResponse`
- **Returns (raw)**: `ApiResult[GetRoutesResponse, GetRoutesErrorBody]`
- **Error**: `GetRoutesErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRoutesResponse` | `aws_api_gateway/models/get_routes_response.py` |
| `GetRoutesErrorBody` | `aws_api_gateway/errors/get_routes_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.routes.update_route

- **Route**: `PATCH /v2/apis/{ApiId}/routes/{RouteId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_route(api_id: str, route_id: str, *, body: V2ApisRoutesRequestUpdateRoute | V2ApisRoutesRequestUpdateRouteDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `route_id`
- **Params**: `api_id` — path `ApiId` · `route_id` — path `RouteId` · `body` — JSON body
- **Returns (parsed)**: `UpdateRouteResult`
- **Returns (raw)**: `ApiResult[UpdateRouteResult, UpdateRouteErrorBody]`
- **Error**: `UpdateRouteErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisRoutesRequestUpdateRoute` | `aws_api_gateway/models/v2_apis_routes_request_update_route.py` |
| `V2ApisRoutesRequestUpdateRouteDict` | `aws_api_gateway/models/v2_apis_routes_request_update_route.py` |
| `UpdateRouteResult` | `aws_api_gateway/models/update_route_result.py` |
| `UpdateRouteErrorBody` | `aws_api_gateway/errors/update_route_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

