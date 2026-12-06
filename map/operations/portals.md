<!-- Generated file — do not edit; regenerated with the SDK. -->

# Portals — operations

Accessor: `client.portals` · Source: `aws_api_gateway/apis/portals.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.portals.create_portal

- **Route**: `POST /v2/portals`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_portal(*, body: V2PortalsRequest | V2PortalsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePortalResponse`
- **Returns (raw)**: `ApiResult[CreatePortalResponse, CreatePortalErrorBody]`
- **Error**: `CreatePortalErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2PortalsRequest` | `aws_api_gateway/models/v2_portals_request.py` |
| `V2PortalsRequestDict` | `aws_api_gateway/models/v2_portals_request.py` |
| `CreatePortalResponse` | `aws_api_gateway/models/create_portal_response.py` |
| `CreatePortalErrorBody` | `aws_api_gateway/errors/create_portal_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.portals.delete_portal

- **Route**: `DELETE /v2/portals/{PortalId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_portal(portal_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_id`
- **Params**: `portal_id` — path `PortalId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeletePortalErrorBody]`
- **Error**: `DeletePortalErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePortalErrorBody` | `aws_api_gateway/errors/delete_portal_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.portals.get_portal

- **Route**: `GET /v2/portals/{PortalId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_portal(portal_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_id`
- **Params**: `portal_id` — path `PortalId`
- **Returns (parsed)**: `GetPortalResponse`
- **Returns (raw)**: `ApiResult[GetPortalResponse, GetPortalErrorBody]`
- **Error**: `GetPortalErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPortalResponse` | `aws_api_gateway/models/get_portal_response.py` |
| `GetPortalErrorBody` | `aws_api_gateway/errors/get_portal_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.portals.list_portals

- **Route**: `GET /v2/portals`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_portals(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPortalsResponse`
- **Returns (raw)**: `ApiResult[ListPortalsResponse, ListPortalsErrorBody]`
- **Error**: `ListPortalsErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPortalsResponse` | `aws_api_gateway/models/list_portals_response.py` |
| `ListPortalsErrorBody` | `aws_api_gateway/errors/list_portals_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.portals.update_portal

- **Route**: `PATCH /v2/portals/{PortalId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_portal(portal_id: str, *, body: V2PortalsRequestUpdatePortal | V2PortalsRequestUpdatePortalDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_id`
- **Params**: `portal_id` — path `PortalId` · `body` — JSON body
- **Returns (parsed)**: `UpdatePortalResponse`
- **Returns (raw)**: `ApiResult[UpdatePortalResponse, UpdatePortalErrorBody]`
- **Error**: `UpdatePortalErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2PortalsRequestUpdatePortal` | `aws_api_gateway/models/v2_portals_request_update_portal.py` |
| `V2PortalsRequestUpdatePortalDict` | `aws_api_gateway/models/v2_portals_request_update_portal.py` |
| `UpdatePortalResponse` | `aws_api_gateway/models/update_portal_response.py` |
| `UpdatePortalErrorBody` | `aws_api_gateway/errors/update_portal_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

