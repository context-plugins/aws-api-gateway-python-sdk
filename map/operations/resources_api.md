<!-- Generated file — do not edit; regenerated with the SDK. -->

# ResourcesApi — operations

Accessor: `client.resources_api` · Source: `aws_api_gateway/apis/resources_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resources_api.create_resource

- **Route**: `POST /restapis/{restApiId}/resources/{parentId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_resource(rest_api_id: str, parent_id: str, *, body: RestapisResourcesRequest | RestapisResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `parent_id`
- **Params**: `rest_api_id` — path `restApiId` · `parent_id` — path `parentId` · `body` — JSON body
- **Returns (parsed)**: `Resource`
- **Returns (raw)**: `ApiResult[Resource, CreateResourceErrorBody]`
- **Error**: `CreateResourceErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesRequest` | `aws_api_gateway/models/restapis_resources_request.py` |
| `RestapisResourcesRequestDict` | `aws_api_gateway/models/restapis_resources_request.py` |
| `Resource` | `aws_api_gateway/models/resource.py` |
| `CreateResourceErrorBody` | `aws_api_gateway/errors/create_resource_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.resources_api.delete_resource

- **Route**: `DELETE /restapis/{restApiId}/resources/{resourceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_resource(rest_api_id: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteResourceErrorBody]`
- **Error**: `DeleteResourceErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteResourceErrorBody` | `aws_api_gateway/errors/delete_resource_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.resources_api.get_resource

- **Route**: `GET /restapis/{restApiId}/resources/{resourceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_resource(rest_api_id: str, resource_id: str, *, embed: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `embed` — query
- **Returns (parsed)**: `Resource`
- **Returns (raw)**: `ApiResult[Resource, GetResourceErrorBody]`
- **Error**: `GetResourceErrorBody` — **Case A (typed)**
- **Error arms**: `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Resource` | `aws_api_gateway/models/resource.py` |
| `GetResourceErrorBody` | `aws_api_gateway/errors/get_resource_error.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.resources_api.get_resources

- **Route**: `GET /restapis/{restApiId}/resources`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_resources(rest_api_id: str, *, position: str | None = None, limit: int | None = None, embed: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `position` — query · `limit` — query · `embed` — query
- **Returns (parsed)**: `Resources`
- **Returns (raw)**: `ApiResult[Resources, GetResourcesErrorBody]`
- **Error**: `GetResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Resources` | `aws_api_gateway/models/resources.py` |
| `GetResourcesErrorBody` | `aws_api_gateway/errors/get_resources_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.resources_api.update_resource

- **Route**: `PATCH /restapis/{restApiId}/resources/{resourceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_resource(rest_api_id: str, resource_id: str, *, body: RestapisResourcesRequestUpdateResource | RestapisResourcesRequestUpdateResourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `body` — JSON body
- **Returns (parsed)**: `Resource`
- **Returns (raw)**: `ApiResult[Resource, UpdateResourceErrorBody]`
- **Error**: `UpdateResourceErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesRequestUpdateResource` | `aws_api_gateway/models/restapis_resources_request_update_resource.py` |
| `RestapisResourcesRequestUpdateResourceDict` | `aws_api_gateway/models/restapis_resources_request_update_resource.py` |
| `Resource` | `aws_api_gateway/models/resource.py` |
| `UpdateResourceErrorBody` | `aws_api_gateway/errors/update_resource_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

