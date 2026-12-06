<!-- Generated file — do not edit; regenerated with the SDK. -->

# AuthorizersApi — operations

Accessor: `client.authorizers_api` · Source: `aws_api_gateway/apis/authorizers_api.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.authorizers_api.create_authorizer

- **Route**: `POST /restapis/{restApiId}/authorizers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_authorizer(rest_api_id: str, *, body: RestapisAuthorizersRequest | RestapisAuthorizersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `body` — JSON body
- **Returns (parsed)**: `Authorizer`
- **Returns (raw)**: `ApiResult[Authorizer, CreateAuthorizerErrorBody]`
- **Error**: `CreateAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisAuthorizersRequest` | `aws_api_gateway/models/restapis_authorizers_request.py` |
| `RestapisAuthorizersRequestDict` | `aws_api_gateway/models/restapis_authorizers_request.py` |
| `Authorizer` | `aws_api_gateway/models/authorizer.py` |
| `CreateAuthorizerErrorBody` | `aws_api_gateway/errors/create_authorizer_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.authorizers_api.create_authorizer_amazon_api_gateway_authorizers_api

- **Route**: `POST /v2/apis/{ApiId}/authorizers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_authorizer_amazon_api_gateway_authorizers_api(api_id: str, *, body: V2ApisAuthorizersRequest | V2ApisAuthorizersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `body` — JSON body
- **Returns (parsed)**: `CreateAuthorizerResponse`
- **Returns (raw)**: `ApiResult[CreateAuthorizerResponse, CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]`
- **Error**: `CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisAuthorizersRequest` | `aws_api_gateway/models/v2_apis_authorizers_request.py` |
| `V2ApisAuthorizersRequestDict` | `aws_api_gateway/models/v2_apis_authorizers_request.py` |
| `CreateAuthorizerResponse` | `aws_api_gateway/models/create_authorizer_response.py` |
| `CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody` | `aws_api_gateway/errors/create_authorizer_amazon_api_gateway_authorizers_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.authorizers_api.delete_authorizer

- **Route**: `DELETE /restapis/{restApiId}/authorizers/{authorizerId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_authorizer(rest_api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `authorizer_id`
- **Params**: `rest_api_id` — path `restApiId` · `authorizer_id` — path `authorizerId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteAuthorizerErrorBody]`
- **Error**: `DeleteAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAuthorizerErrorBody` | `aws_api_gateway/errors/delete_authorizer_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.authorizers_api.delete_authorizer_amazon_api_gateway_authorizers_api

- **Route**: `DELETE /v2/apis/{ApiId}/authorizers/{AuthorizerId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_authorizer_amazon_api_gateway_authorizers_api(api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `authorizer_id`
- **Params**: `api_id` — path `ApiId` · `authorizer_id` — path `AuthorizerId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]`
- **Error**: `DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody` | `aws_api_gateway/errors/delete_authorizer_amazon_api_gateway_authorizers_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.authorizers_api.get_authorizer

- **Route**: `GET /restapis/{restApiId}/authorizers/{authorizerId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_authorizer(rest_api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `authorizer_id`
- **Params**: `rest_api_id` — path `restApiId` · `authorizer_id` — path `authorizerId`
- **Returns (parsed)**: `Authorizer`
- **Returns (raw)**: `ApiResult[Authorizer, GetAuthorizerErrorBody]`
- **Error**: `GetAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Authorizer` | `aws_api_gateway/models/authorizer.py` |
| `GetAuthorizerErrorBody` | `aws_api_gateway/errors/get_authorizer_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.authorizers_api.get_authorizer_amazon_api_gateway_authorizers_api

- **Route**: `GET /v2/apis/{ApiId}/authorizers/{AuthorizerId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_authorizer_amazon_api_gateway_authorizers_api(api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `authorizer_id`
- **Params**: `api_id` — path `ApiId` · `authorizer_id` — path `AuthorizerId`
- **Returns (parsed)**: `GetAuthorizerResponse`
- **Returns (raw)**: `ApiResult[GetAuthorizerResponse, GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]`
- **Error**: `GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAuthorizerResponse` | `aws_api_gateway/models/get_authorizer_response.py` |
| `GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody` | `aws_api_gateway/errors/get_authorizer_amazon_api_gateway_authorizers_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.authorizers_api.get_authorizers

- **Route**: `GET /restapis/{restApiId}/authorizers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_authorizers(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `position` — query · `limit` — query
- **Returns (parsed)**: `Authorizers`
- **Returns (raw)**: `ApiResult[Authorizers, GetAuthorizersErrorBody]`
- **Error**: `GetAuthorizersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Authorizers` | `aws_api_gateway/models/authorizers.py` |
| `GetAuthorizersErrorBody` | `aws_api_gateway/errors/get_authorizers_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.authorizers_api.get_authorizers_amazon_api_gateway_authorizers_api

- **Route**: `GET /v2/apis/{ApiId}/authorizers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_authorizers_amazon_api_gateway_authorizers_api(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetAuthorizersResponse`
- **Returns (raw)**: `ApiResult[GetAuthorizersResponse, GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody]`
- **Error**: `GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAuthorizersResponse` | `aws_api_gateway/models/get_authorizers_response.py` |
| `GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody` | `aws_api_gateway/errors/get_authorizers_amazon_api_gateway_authorizers_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.authorizers_api.test_invoke_authorizer

- **Route**: `POST /restapis/{restApiId}/authorizers/{authorizerId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def test_invoke_authorizer(rest_api_id: str, authorizer_id: str, *, body: RestapisAuthorizersRequestTestInvokeAuthorizer | RestapisAuthorizersRequestTestInvokeAuthorizerDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `authorizer_id`
- **Params**: `rest_api_id` — path `restApiId` · `authorizer_id` — path `authorizerId` · `body` — JSON body
- **Returns (parsed)**: `TestInvokeAuthorizerResponse`
- **Returns (raw)**: `ApiResult[TestInvokeAuthorizerResponse, TestInvokeAuthorizerErrorBody]`
- **Error**: `TestInvokeAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisAuthorizersRequestTestInvokeAuthorizer` | `aws_api_gateway/models/restapis_authorizers_request_test_invoke_authorizer.py` |
| `RestapisAuthorizersRequestTestInvokeAuthorizerDict` | `aws_api_gateway/models/restapis_authorizers_request_test_invoke_authorizer.py` |
| `TestInvokeAuthorizerResponse` | `aws_api_gateway/models/test_invoke_authorizer_response.py` |
| `TestInvokeAuthorizerErrorBody` | `aws_api_gateway/errors/test_invoke_authorizer_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.authorizers_api.update_authorizer

- **Route**: `PATCH /restapis/{restApiId}/authorizers/{authorizerId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_authorizer(rest_api_id: str, authorizer_id: str, *, body: RestapisAuthorizersRequestUpdateAuthorizer | RestapisAuthorizersRequestUpdateAuthorizerDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `authorizer_id`
- **Params**: `rest_api_id` — path `restApiId` · `authorizer_id` — path `authorizerId` · `body` — JSON body
- **Returns (parsed)**: `Authorizer`
- **Returns (raw)**: `ApiResult[Authorizer, UpdateAuthorizerErrorBody]`
- **Error**: `UpdateAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisAuthorizersRequestUpdateAuthorizer` | `aws_api_gateway/models/restapis_authorizers_request_update_authorizer.py` |
| `RestapisAuthorizersRequestUpdateAuthorizerDict` | `aws_api_gateway/models/restapis_authorizers_request_update_authorizer.py` |
| `Authorizer` | `aws_api_gateway/models/authorizer.py` |
| `UpdateAuthorizerErrorBody` | `aws_api_gateway/errors/update_authorizer_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.authorizers_api.update_authorizer_amazon_api_gateway_authorizers_api

- **Route**: `PATCH /v2/apis/{ApiId}/authorizers/{AuthorizerId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_authorizer_amazon_api_gateway_authorizers_api(api_id: str, authorizer_id: str, *, body: V2ApisAuthorizersRequestUpdateAuthorizer | V2ApisAuthorizersRequestUpdateAuthorizerDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `authorizer_id`
- **Params**: `api_id` — path `ApiId` · `authorizer_id` — path `AuthorizerId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAuthorizerResponse`
- **Returns (raw)**: `ApiResult[UpdateAuthorizerResponse, UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]`
- **Error**: `UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisAuthorizersRequestUpdateAuthorizer` | `aws_api_gateway/models/v2_apis_authorizers_request_update_authorizer.py` |
| `V2ApisAuthorizersRequestUpdateAuthorizerDict` | `aws_api_gateway/models/v2_apis_authorizers_request_update_authorizer.py` |
| `UpdateAuthorizerResponse` | `aws_api_gateway/models/update_authorizer_response.py` |
| `UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody` | `aws_api_gateway/errors/update_authorizer_amazon_api_gateway_authorizers_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

