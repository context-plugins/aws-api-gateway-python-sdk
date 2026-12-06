<!-- Generated file — do not edit; regenerated with the SDK. -->

# Sharingpolicy — operations

Accessor: `client.sharingpolicy` · Source: `aws_api_gateway/apis/sharingpolicy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sharingpolicy.delete_portal_product_sharing_policy

- **Route**: `DELETE /v2/portalproducts/{PortalProductId}/sharingpolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_portal_product_sharing_policy(portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`
- **Params**: `portal_product_id` — path `PortalProductId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeletePortalProductSharingPolicyErrorBody]`
- **Error**: `DeletePortalProductSharingPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePortalProductSharingPolicyErrorBody` | `aws_api_gateway/errors/delete_portal_product_sharing_policy_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.sharingpolicy.get_portal_product_sharing_policy

- **Route**: `GET /v2/portalproducts/{PortalProductId}/sharingpolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_portal_product_sharing_policy(portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`
- **Params**: `portal_product_id` — path `PortalProductId`
- **Returns (parsed)**: `GetPortalProductSharingPolicyResponse`
- **Returns (raw)**: `ApiResult[GetPortalProductSharingPolicyResponse, GetPortalProductSharingPolicyErrorBody]`
- **Error**: `GetPortalProductSharingPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPortalProductSharingPolicyResponse` | `aws_api_gateway/models/get_portal_product_sharing_policy_response.py` |
| `GetPortalProductSharingPolicyErrorBody` | `aws_api_gateway/errors/get_portal_product_sharing_policy_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.sharingpolicy.put_portal_product_sharing_policy

- **Route**: `PUT /v2/portalproducts/{PortalProductId}/sharingpolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_portal_product_sharing_policy(portal_product_id: str, *, body: V2PortalproductsSharingpolicyRequest | V2PortalproductsSharingpolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_product_id`
- **Params**: `portal_product_id` — path `PortalProductId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutPortalProductSharingPolicyErrorBody]`
- **Error**: `PutPortalProductSharingPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2PortalproductsSharingpolicyRequest` | `aws_api_gateway/models/v2_portalproducts_sharingpolicy_request.py` |
| `V2PortalproductsSharingpolicyRequestDict` | `aws_api_gateway/models/v2_portalproducts_sharingpolicy_request.py` |
| `PutPortalProductSharingPolicyErrorBody` | `aws_api_gateway/errors/put_portal_product_sharing_policy_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

