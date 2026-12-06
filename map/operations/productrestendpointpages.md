<!-- Generated file — do not edit; regenerated with the SDK. -->

# Productrestendpointpages — operations

Accessor: `client.productrestendpointpages` · Source: `aws_api_gateway/apis/productrestendpointpages.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.productrestendpointpages.create_product_rest_endpoint_page

- **Route**: `POST /v2/portalproducts/{PortalProductId}/productrestendpointpages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_product_rest_endpoint_page(portal_product_id: str, *, body: V2PortalproductsProductrestendpointpagesRequest | V2PortalproductsProductrestendpointpagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `body` — JSON body
- **Returns (parsed)**: `CreateProductRestEndpointPageResponse`
- **Returns (raw)**: `ApiResult[CreateProductRestEndpointPageResponse, CreateProductRestEndpointPageErrorBody]`
- **Error**: `CreateProductRestEndpointPageErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2PortalproductsProductrestendpointpagesRequest` | `aws_api_gateway/models/v2_portalproducts_productrestendpointpages_request.py` |
| `V2PortalproductsProductrestendpointpagesRequestDict` | `aws_api_gateway/models/v2_portalproducts_productrestendpointpages_request.py` |
| `CreateProductRestEndpointPageResponse` | `aws_api_gateway/models/create_product_rest_endpoint_page_response.py` |
| `CreateProductRestEndpointPageErrorBody` | `aws_api_gateway/errors/create_product_rest_endpoint_page_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.productrestendpointpages.delete_product_rest_endpoint_page

- **Route**: `DELETE /v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_product_rest_endpoint_page(portal_product_id: str, product_rest_endpoint_page_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`, `product_rest_endpoint_page_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `product_rest_endpoint_page_id` — path `ProductRestEndpointPageId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteProductRestEndpointPageErrorBody]`
- **Error**: `DeleteProductRestEndpointPageErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProductRestEndpointPageErrorBody` | `aws_api_gateway/errors/delete_product_rest_endpoint_page_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.productrestendpointpages.get_product_rest_endpoint_page

- **Route**: `GET /v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_product_rest_endpoint_page(portal_product_id: str, product_rest_endpoint_page_id: str, *, include_raw_display_content: str | None = None, resource_owner_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`, `product_rest_endpoint_page_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `product_rest_endpoint_page_id` — path `ProductRestEndpointPageId` · `include_raw_display_content` — query `includeRawDisplayContent` · `resource_owner_account_id` — query `resourceOwnerAccountId`
- **Returns (parsed)**: `GetProductRestEndpointPageResponse`
- **Returns (raw)**: `ApiResult[GetProductRestEndpointPageResponse, GetProductRestEndpointPageErrorBody]`
- **Error**: `GetProductRestEndpointPageErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProductRestEndpointPageResponse` | `aws_api_gateway/models/get_product_rest_endpoint_page_response.py` |
| `GetProductRestEndpointPageErrorBody` | `aws_api_gateway/errors/get_product_rest_endpoint_page_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.productrestendpointpages.list_product_rest_endpoint_pages

- **Route**: `GET /v2/portalproducts/{PortalProductId}/productrestendpointpages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_product_rest_endpoint_pages(portal_product_id: str, *, max_results: str | None = None, next_token: str | None = None, resource_owner_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `resource_owner_account_id` — query `resourceOwnerAccountId`
- **Returns (parsed)**: `ListProductRestEndpointPagesResponse`
- **Returns (raw)**: `ApiResult[ListProductRestEndpointPagesResponse, ListProductRestEndpointPagesErrorBody]`
- **Error**: `ListProductRestEndpointPagesErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProductRestEndpointPagesResponse` | `aws_api_gateway/models/list_product_rest_endpoint_pages_response.py` |
| `ListProductRestEndpointPagesErrorBody` | `aws_api_gateway/errors/list_product_rest_endpoint_pages_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.productrestendpointpages.update_product_rest_endpoint_page

- **Route**: `PATCH /v2/portalproducts/{PortalProductId}/productrestendpointpages/{ProductRestEndpointPageId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_product_rest_endpoint_page(portal_product_id: str, product_rest_endpoint_page_id: str, *, body: V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage | V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`, `product_rest_endpoint_page_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `product_rest_endpoint_page_id` — path `ProductRestEndpointPageId` · `body` — JSON body
- **Returns (parsed)**: `UpdateProductRestEndpointPageResponse`
- **Returns (raw)**: `ApiResult[UpdateProductRestEndpointPageResponse, UpdateProductRestEndpointPageErrorBody]`
- **Error**: `UpdateProductRestEndpointPageErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage` | `aws_api_gateway/models/v2_portalproducts_productrestendpointpages_request_update_product_rest_endpoint_page.py` |
| `V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict` | `aws_api_gateway/models/v2_portalproducts_productrestendpointpages_request_update_product_rest_endpoint_page.py` |
| `UpdateProductRestEndpointPageResponse` | `aws_api_gateway/models/update_product_rest_endpoint_page_response.py` |
| `UpdateProductRestEndpointPageErrorBody` | `aws_api_gateway/errors/update_product_rest_endpoint_page_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

