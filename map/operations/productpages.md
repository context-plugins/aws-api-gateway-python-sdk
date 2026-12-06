<!-- Generated file — do not edit; regenerated with the SDK. -->

# Productpages — operations

Accessor: `client.productpages` · Source: `aws_api_gateway/apis/productpages.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.productpages.create_product_page

- **Route**: `POST /v2/portalproducts/{PortalProductId}/productpages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_product_page(portal_product_id: str, *, body: V2PortalproductsProductpagesRequest | V2PortalproductsProductpagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `body` — JSON body
- **Returns (parsed)**: `CreateProductPageResponse`
- **Returns (raw)**: `ApiResult[CreateProductPageResponse, CreateProductPageErrorBody]`
- **Error**: `CreateProductPageErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2PortalproductsProductpagesRequest` | `aws_api_gateway/models/v2_portalproducts_productpages_request.py` |
| `V2PortalproductsProductpagesRequestDict` | `aws_api_gateway/models/v2_portalproducts_productpages_request.py` |
| `CreateProductPageResponse` | `aws_api_gateway/models/create_product_page_response.py` |
| `CreateProductPageErrorBody` | `aws_api_gateway/errors/create_product_page_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.productpages.delete_product_page

- **Route**: `DELETE /v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_product_page(portal_product_id: str, product_page_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`, `product_page_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `product_page_id` — path `ProductPageId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteProductPageErrorBody]`
- **Error**: `DeleteProductPageErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProductPageErrorBody` | `aws_api_gateway/errors/delete_product_page_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.productpages.get_product_page

- **Route**: `GET /v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_product_page(portal_product_id: str, product_page_id: str, *, resource_owner_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`, `product_page_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `product_page_id` — path `ProductPageId` · `resource_owner_account_id` — query `resourceOwnerAccountId`
- **Returns (parsed)**: `GetProductPageResponse`
- **Returns (raw)**: `ApiResult[GetProductPageResponse, GetProductPageErrorBody]`
- **Error**: `GetProductPageErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProductPageResponse` | `aws_api_gateway/models/get_product_page_response.py` |
| `GetProductPageErrorBody` | `aws_api_gateway/errors/get_product_page_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.productpages.list_product_pages

- **Route**: `GET /v2/portalproducts/{PortalProductId}/productpages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_product_pages(portal_product_id: str, *, max_results: str | None = None, next_token: str | None = None, resource_owner_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `resource_owner_account_id` — query `resourceOwnerAccountId`
- **Returns (parsed)**: `ListProductPagesResponse`
- **Returns (raw)**: `ApiResult[ListProductPagesResponse, ListProductPagesErrorBody]`
- **Error**: `ListProductPagesErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProductPagesResponse` | `aws_api_gateway/models/list_product_pages_response.py` |
| `ListProductPagesErrorBody` | `aws_api_gateway/errors/list_product_pages_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.productpages.update_product_page

- **Route**: `PATCH /v2/portalproducts/{PortalProductId}/productpages/{ProductPageId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_product_page(portal_product_id: str, product_page_id: str, *, body: V2PortalproductsProductpagesRequestUpdateProductPage | V2PortalproductsProductpagesRequestUpdateProductPageDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`, `product_page_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `product_page_id` — path `ProductPageId` · `body` — JSON body
- **Returns (parsed)**: `UpdateProductPageResponse`
- **Returns (raw)**: `ApiResult[UpdateProductPageResponse, UpdateProductPageErrorBody]`
- **Error**: `UpdateProductPageErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2PortalproductsProductpagesRequestUpdateProductPage` | `aws_api_gateway/models/v2_portalproducts_productpages_request_update_product_page.py` |
| `V2PortalproductsProductpagesRequestUpdateProductPageDict` | `aws_api_gateway/models/v2_portalproducts_productpages_request_update_product_page.py` |
| `UpdateProductPageResponse` | `aws_api_gateway/models/update_product_page_response.py` |
| `UpdateProductPageErrorBody` | `aws_api_gateway/errors/update_product_page_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

