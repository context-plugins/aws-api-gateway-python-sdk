<!-- Generated file — do not edit; regenerated with the SDK. -->

# Portalproducts — operations

Accessor: `client.portalproducts` · Source: `aws_api_gateway/apis/portalproducts.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.portalproducts.create_portal_product

- **Route**: `POST /v2/portalproducts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_portal_product(*, body: V2PortalproductsRequest | V2PortalproductsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePortalProductResponse`
- **Returns (raw)**: `ApiResult[CreatePortalProductResponse, CreatePortalProductErrorBody]`
- **Error**: `CreatePortalProductErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2PortalproductsRequest` | `aws_api_gateway/models/v2_portalproducts_request.py` |
| `V2PortalproductsRequestDict` | `aws_api_gateway/models/v2_portalproducts_request.py` |
| `CreatePortalProductResponse` | `aws_api_gateway/models/create_portal_product_response.py` |
| `CreatePortalProductErrorBody` | `aws_api_gateway/errors/create_portal_product_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.portalproducts.delete_portal_product

- **Route**: `DELETE /v2/portalproducts/{PortalProductId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_portal_product(portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`
- **Params**: `portal_product_id` — path `PortalProductId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeletePortalProductErrorBody]`
- **Error**: `DeletePortalProductErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePortalProductErrorBody` | `aws_api_gateway/errors/delete_portal_product_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.portalproducts.get_portal_product

- **Route**: `GET /v2/portalproducts/{PortalProductId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_portal_product(portal_product_id: str, *, resource_owner_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `resource_owner_account_id` — query `resourceOwnerAccountId`
- **Returns (parsed)**: `GetPortalProductResponse`
- **Returns (raw)**: `ApiResult[GetPortalProductResponse, GetPortalProductErrorBody]`
- **Error**: `GetPortalProductErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPortalProductResponse` | `aws_api_gateway/models/get_portal_product_response.py` |
| `GetPortalProductErrorBody` | `aws_api_gateway/errors/get_portal_product_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.portalproducts.list_portal_products

- **Route**: `GET /v2/portalproducts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_portal_products(*, max_results: str | None = None, next_token: str | None = None, resource_owner: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `resource_owner` — query `resourceOwner`
- **Returns (parsed)**: `ListPortalProductsResponse`
- **Returns (raw)**: `ApiResult[ListPortalProductsResponse, ListPortalProductsErrorBody]`
- **Error**: `ListPortalProductsErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPortalProductsResponse` | `aws_api_gateway/models/list_portal_products_response.py` |
| `ListPortalProductsErrorBody` | `aws_api_gateway/errors/list_portal_products_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.portalproducts.update_portal_product

- **Route**: `PATCH /v2/portalproducts/{PortalProductId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_portal_product(portal_product_id: str, *, body: V2PortalproductsRequestUpdatePortalProduct | V2PortalproductsRequestUpdatePortalProductDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `body` — JSON body
- **Returns (parsed)**: `UpdatePortalProductResponse`
- **Returns (raw)**: `ApiResult[UpdatePortalProductResponse, UpdatePortalProductErrorBody]`
- **Error**: `UpdatePortalProductErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2PortalproductsRequestUpdatePortalProduct` | `aws_api_gateway/models/v2_portalproducts_request_update_portal_product.py` |
| `V2PortalproductsRequestUpdatePortalProductDict` | `aws_api_gateway/models/v2_portalproducts_request_update_portal_product.py` |
| `UpdatePortalProductResponse` | `aws_api_gateway/models/update_portal_product_response.py` |
| `UpdatePortalProductErrorBody` | `aws_api_gateway/errors/update_portal_product_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

