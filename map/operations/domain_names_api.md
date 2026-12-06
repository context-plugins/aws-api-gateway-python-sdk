<!-- Generated file — do not edit; regenerated with the SDK. -->

# DomainNamesApi — operations

Accessor: `client.domain_names_api` · Source: `aws_api_gateway/apis/domain_names_api.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domain_names_api.create_domain_name

- **Route**: `POST /domainnames`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_domain_name(*, body: DomainnamesRequest | DomainnamesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DomainName`
- **Returns (raw)**: `ApiResult[DomainName, CreateDomainNameErrorBody]`
- **Error**: `CreateDomainNameErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainnamesRequest` | `aws_api_gateway/models/domainnames_request.py` |
| `DomainnamesRequestDict` | `aws_api_gateway/models/domainnames_request.py` |
| `DomainName` | `aws_api_gateway/models/domain_name.py` |
| `CreateDomainNameErrorBody` | `aws_api_gateway/errors/create_domain_name_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.domain_names_api.create_domain_name1

- **Route**: `POST /v2/domainnames`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_domain_name1(*, body: V2DomainnamesRequest | V2DomainnamesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDomainNameResponse`
- **Returns (raw)**: `ApiResult[CreateDomainNameResponse, CreateDomainName1ErrorBody]`
- **Error**: `CreateDomainName1ErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainnamesRequest` | `aws_api_gateway/models/v2_domainnames_request.py` |
| `V2DomainnamesRequestDict` | `aws_api_gateway/models/v2_domainnames_request.py` |
| `CreateDomainNameResponse` | `aws_api_gateway/models/create_domain_name_response.py` |
| `CreateDomainName1ErrorBody` | `aws_api_gateway/errors/create_domain_name1_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.domain_names_api.delete_domain_name

- **Route**: `DELETE /domainnames/{domainName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_domain_name(domain_name: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `domainName` · `domain_name_id` — query `domainNameId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDomainNameErrorBody]`
- **Error**: `DeleteDomainNameErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainNameErrorBody` | `aws_api_gateway/errors/delete_domain_name_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.domain_names_api.delete_domain_name_amazon_api_gateway_domain_names_api

- **Route**: `DELETE /v2/domainnames/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_domain_name_amazon_api_gateway_domain_names_api(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody]`
- **Error**: `DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody` | `aws_api_gateway/errors/delete_domain_name_amazon_api_gateway_domain_names_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.domain_names_api.get_domain_name

- **Route**: `GET /domainnames/{domainName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_domain_name(domain_name: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `domainName` · `domain_name_id` — query `domainNameId`
- **Returns (parsed)**: `DomainName`
- **Returns (raw)**: `ApiResult[DomainName, GetDomainNameErrorBody]`
- **Error**: `GetDomainNameErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainName` | `aws_api_gateway/models/domain_name.py` |
| `GetDomainNameErrorBody` | `aws_api_gateway/errors/get_domain_name_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.domain_names_api.get_domain_name_amazon_api_gateway_domain_names_api

- **Route**: `GET /v2/domainnames/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_domain_name_amazon_api_gateway_domain_names_api(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `GetDomainNameResponse`
- **Returns (raw)**: `ApiResult[GetDomainNameResponse, GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody]`
- **Error**: `GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainNameResponse` | `aws_api_gateway/models/get_domain_name_response.py` |
| `GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody` | `aws_api_gateway/errors/get_domain_name_amazon_api_gateway_domain_names_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.domain_names_api.get_domain_names

- **Route**: `GET /domainnames`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_domain_names(*, position: str | None = None, limit: int | None = None, resource_owner: ResourceOwnerOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `position` — query · `limit` — query · `resource_owner` — query `resourceOwner`
- **Returns (parsed)**: `DomainNames`
- **Returns (raw)**: `ApiResult[DomainNames, GetDomainNamesErrorBody]`
- **Error**: `GetDomainNamesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceOwnerOrStr` | `aws_api_gateway/models/enums/resource_owner.py` |
| `DomainNames` | `aws_api_gateway/models/domain_names.py` |
| `GetDomainNamesErrorBody` | `aws_api_gateway/errors/get_domain_names_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.domain_names_api.get_domain_names_amazon_api_gateway_domain_names_api

- **Route**: `GET /v2/domainnames`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_domain_names_amazon_api_gateway_domain_names_api(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetDomainNamesResponse`
- **Returns (raw)**: `ApiResult[GetDomainNamesResponse, GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody]`
- **Error**: `GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainNamesResponse` | `aws_api_gateway/models/get_domain_names_response.py` |
| `GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody` | `aws_api_gateway/errors/get_domain_names_amazon_api_gateway_domain_names_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.domain_names_api.update_domain_name

- **Route**: `PATCH /domainnames/{domainName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_domain_name(domain_name: str, *, domain_name_id: str | None = None, body: DomainnamesRequestUpdateDomainName | DomainnamesRequestUpdateDomainNameDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `domainName` · `domain_name_id` — query `domainNameId` · `body` — JSON body
- **Returns (parsed)**: `DomainName`
- **Returns (raw)**: `ApiResult[DomainName, UpdateDomainNameErrorBody]`
- **Error**: `UpdateDomainNameErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainnamesRequestUpdateDomainName` | `aws_api_gateway/models/domainnames_request_update_domain_name.py` |
| `DomainnamesRequestUpdateDomainNameDict` | `aws_api_gateway/models/domainnames_request_update_domain_name.py` |
| `DomainName` | `aws_api_gateway/models/domain_name.py` |
| `UpdateDomainNameErrorBody` | `aws_api_gateway/errors/update_domain_name_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.domain_names_api.update_domain_name_amazon_api_gateway_domain_names_api

- **Route**: `PATCH /v2/domainnames/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_domain_name_amazon_api_gateway_domain_names_api(domain_name: str, *, body: V2DomainnamesRequestUpdateDomainName | V2DomainnamesRequestUpdateDomainNameDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateDomainNameResponse`
- **Returns (raw)**: `ApiResult[UpdateDomainNameResponse, UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody]`
- **Error**: `UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainnamesRequestUpdateDomainName` | `aws_api_gateway/models/v2_domainnames_request_update_domain_name.py` |
| `V2DomainnamesRequestUpdateDomainNameDict` | `aws_api_gateway/models/v2_domainnames_request_update_domain_name.py` |
| `UpdateDomainNameResponse` | `aws_api_gateway/models/update_domain_name_response.py` |
| `UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody` | `aws_api_gateway/errors/update_domain_name_amazon_api_gateway_domain_names_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

