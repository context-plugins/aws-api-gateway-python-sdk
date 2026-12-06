<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpclinksApi — operations

Accessor: `client.vpclinks_api` · Source: `aws_api_gateway/apis/vpclinks_api.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpclinks_api.create_vpc_link

- **Route**: `POST /vpclinks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc_link(*, body: VpclinksRequest | VpclinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `VpcLink`
- **Returns (raw)**: `ApiResult[VpcLink, CreateVpcLinkErrorBody]`
- **Error**: `CreateVpcLinkErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VpclinksRequest` | `aws_api_gateway/models/vpclinks_request.py` |
| `VpclinksRequestDict` | `aws_api_gateway/models/vpclinks_request.py` |
| `VpcLink` | `aws_api_gateway/models/vpc_link.py` |
| `CreateVpcLinkErrorBody` | `aws_api_gateway/errors/create_vpc_link_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.vpclinks_api.create_vpc_link1

- **Route**: `POST /v2/vpclinks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vpc_link1(*, body: V2VpclinksRequest | V2VpclinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateVpcLinkResponse`
- **Returns (raw)**: `ApiResult[CreateVpcLinkResponse, CreateVpcLink1ErrorBody]`
- **Error**: `CreateVpcLink1ErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2VpclinksRequest` | `aws_api_gateway/models/v2_vpclinks_request.py` |
| `V2VpclinksRequestDict` | `aws_api_gateway/models/v2_vpclinks_request.py` |
| `CreateVpcLinkResponse` | `aws_api_gateway/models/create_vpc_link_response.py` |
| `CreateVpcLink1ErrorBody` | `aws_api_gateway/errors/create_vpc_link1_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.vpclinks_api.delete_vpc_link

- **Route**: `DELETE /vpclinks/{vpcLinkId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc_link(vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vpc_link_id`
- **Params**: `vpc_link_id` — path `vpcLinkId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteVpcLinkErrorBody]`
- **Error**: `DeleteVpcLinkErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteVpcLinkErrorBody` | `aws_api_gateway/errors/delete_vpc_link_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.vpclinks_api.delete_vpc_link1

- **Route**: `DELETE /v2/vpclinks/{VpcLinkId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vpc_link1(vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vpc_link_id`
- **Params**: `vpc_link_id` — path `VpcLinkId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteVpcLink1ErrorBody]`
- **Error**: `DeleteVpcLink1ErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteVpcLink1ErrorBody` | `aws_api_gateway/errors/delete_vpc_link1_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.vpclinks_api.get_vpc_link

- **Route**: `GET /vpclinks/{vpcLinkId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_vpc_link(vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vpc_link_id`
- **Params**: `vpc_link_id` — path `vpcLinkId`
- **Returns (parsed)**: `VpcLink`
- **Returns (raw)**: `ApiResult[VpcLink, GetVpcLinkErrorBody]`
- **Error**: `GetVpcLinkErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VpcLink` | `aws_api_gateway/models/vpc_link.py` |
| `GetVpcLinkErrorBody` | `aws_api_gateway/errors/get_vpc_link_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.vpclinks_api.get_vpc_link1

- **Route**: `GET /v2/vpclinks/{VpcLinkId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_vpc_link1(vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vpc_link_id`
- **Params**: `vpc_link_id` — path `VpcLinkId`
- **Returns (parsed)**: `GetVpcLinkResponse`
- **Returns (raw)**: `ApiResult[GetVpcLinkResponse, GetVpcLink1ErrorBody]`
- **Error**: `GetVpcLink1ErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetVpcLinkResponse` | `aws_api_gateway/models/get_vpc_link_response.py` |
| `GetVpcLink1ErrorBody` | `aws_api_gateway/errors/get_vpc_link1_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.vpclinks_api.get_vpc_links

- **Route**: `GET /vpclinks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_vpc_links(*, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `position` — query · `limit` — query
- **Returns (parsed)**: `VpcLinks`
- **Returns (raw)**: `ApiResult[VpcLinks, GetVpcLinksErrorBody]`
- **Error**: `GetVpcLinksErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VpcLinks` | `aws_api_gateway/models/vpc_links.py` |
| `GetVpcLinksErrorBody` | `aws_api_gateway/errors/get_vpc_links_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.vpclinks_api.get_vpc_links_amazon_api_gateway_vpclinks_api

- **Route**: `GET /v2/vpclinks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_vpc_links_amazon_api_gateway_vpclinks_api(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetVpcLinksResponse`
- **Returns (raw)**: `ApiResult[GetVpcLinksResponse, GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody]`
- **Error**: `GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetVpcLinksResponse` | `aws_api_gateway/models/get_vpc_links_response.py` |
| `GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody` | `aws_api_gateway/errors/get_vpc_links_amazon_api_gateway_vpclinks_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.vpclinks_api.update_vpc_link

- **Route**: `PATCH /vpclinks/{vpcLinkId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_vpc_link(vpc_link_id: str, *, body: VpclinksRequestUpdateVpcLink | VpclinksRequestUpdateVpcLinkDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vpc_link_id`
- **Params**: `vpc_link_id` — path `vpcLinkId` · `body` — JSON body
- **Returns (parsed)**: `VpcLink`
- **Returns (raw)**: `ApiResult[VpcLink, UpdateVpcLinkErrorBody]`
- **Error**: `UpdateVpcLinkErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VpclinksRequestUpdateVpcLink` | `aws_api_gateway/models/vpclinks_request_update_vpc_link.py` |
| `VpclinksRequestUpdateVpcLinkDict` | `aws_api_gateway/models/vpclinks_request_update_vpc_link.py` |
| `VpcLink` | `aws_api_gateway/models/vpc_link.py` |
| `UpdateVpcLinkErrorBody` | `aws_api_gateway/errors/update_vpc_link_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.vpclinks_api.update_vpc_link1

- **Route**: `PATCH /v2/vpclinks/{VpcLinkId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_vpc_link1(vpc_link_id: str, *, body: V2VpclinksRequestUpdateVpcLink | V2VpclinksRequestUpdateVpcLinkDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vpc_link_id`
- **Params**: `vpc_link_id` — path `VpcLinkId` · `body` — JSON body
- **Returns (parsed)**: `UpdateVpcLinkResponse`
- **Returns (raw)**: `ApiResult[UpdateVpcLinkResponse, UpdateVpcLink1ErrorBody]`
- **Error**: `UpdateVpcLink1ErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2VpclinksRequestUpdateVpcLink` | `aws_api_gateway/models/v2_vpclinks_request_update_vpc_link.py` |
| `V2VpclinksRequestUpdateVpcLinkDict` | `aws_api_gateway/models/v2_vpclinks_request_update_vpc_link.py` |
| `UpdateVpcLinkResponse` | `aws_api_gateway/models/update_vpc_link_response.py` |
| `UpdateVpcLink1ErrorBody` | `aws_api_gateway/errors/update_vpc_link1_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

