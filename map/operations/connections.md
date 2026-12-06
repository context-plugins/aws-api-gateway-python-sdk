<!-- Generated file — do not edit; regenerated with the SDK. -->

# Connections — operations

Accessor: `client.connections` · Source: `aws_api_gateway/apis/connections.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connections.delete_connection

- **Route**: `DELETE /@connections/{ConnectionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_api_gateway_connections_api`
- **Signature**: `def delete_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connection_id`
- **Params**: `connection_id` — path `ConnectionId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteConnectionErrorBody]`
- **Error**: `DeleteConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [403, 410, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectionErrorBody` | `aws_api_gateway/errors/delete_connection_error.py` |

### client.connections.get_connection

- **Route**: `GET /@connections/{ConnectionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_api_gateway_connections_api`
- **Signature**: `def get_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connection_id`
- **Params**: `connection_id` — path `ConnectionId`
- **Returns (parsed)**: `GetConnectionResponse`
- **Returns (raw)**: `ApiResult[GetConnectionResponse, GetConnectionErrorBody]`
- **Error**: `GetConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [403, 410, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectionResponse` | `aws_api_gateway/models/get_connection_response.py` |
| `GetConnectionErrorBody` | `aws_api_gateway/errors/get_connection_error.py` |

### client.connections.post_to_connection

- **Route**: `POST /@connections/{ConnectionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_api_gateway_connections_api`
- **Signature**: `def post_to_connection(connection_id: str, *, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connection_id`
- **Params**: `connection_id` — path `ConnectionId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PostToConnectionErrorBody]`
- **Error**: `PostToConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [403, 410, 429] · `PayloadTooLargeException` [413] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PostToConnectionErrorBody` | `aws_api_gateway/errors/post_to_connection_error.py` |
| `PayloadTooLargeException` | `aws_api_gateway/models/payload_too_large_exception.py` |

