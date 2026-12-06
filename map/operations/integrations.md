<!-- Generated file — do not edit; regenerated with the SDK. -->

# Integrations — operations

Accessor: `client.integrations` · Source: `aws_api_gateway/apis/integrations.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.integrations.create_integration

- **Route**: `POST /v2/apis/{ApiId}/integrations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_integration(api_id: str, *, body: V2ApisIntegrationsRequest | V2ApisIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `body` — JSON body
- **Returns (parsed)**: `CreateIntegrationResult`
- **Returns (raw)**: `ApiResult[CreateIntegrationResult, CreateIntegrationErrorBody]`
- **Error**: `CreateIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisIntegrationsRequest` | `aws_api_gateway/models/v2_apis_integrations_request.py` |
| `V2ApisIntegrationsRequestDict` | `aws_api_gateway/models/v2_apis_integrations_request.py` |
| `CreateIntegrationResult` | `aws_api_gateway/models/create_integration_result.py` |
| `CreateIntegrationErrorBody` | `aws_api_gateway/errors/create_integration_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.integrations.delete_integration

- **Route**: `DELETE /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_integration(rest_api_id: str, resource_id: str, http_method: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteIntegrationErrorBody]`
- **Error**: `DeleteIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIntegrationErrorBody` | `aws_api_gateway/errors/delete_integration_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.integrations.delete_integration_response2

- **Route**: `DELETE /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_integration_response2(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`, `status_code`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `status_code` — path `statusCode`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteIntegrationResponse2ErrorBody]`
- **Error**: `DeleteIntegrationResponse2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIntegrationResponse2ErrorBody` | `aws_api_gateway/errors/delete_integration_response2_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.integrations.delete_integration_amazon_api_gateway_integrations_api

- **Route**: `DELETE /v2/apis/{ApiId}/integrations/{IntegrationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_integration_amazon_api_gateway_integrations_api(api_id: str, integration_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `integration_id`
- **Params**: `api_id` — path `ApiId` · `integration_id` — path `IntegrationId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody]`
- **Error**: `DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody` | `aws_api_gateway/errors/delete_integration_amazon_api_gateway_integrations_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.integrations.get_integration

- **Route**: `GET /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_integration(rest_api_id: str, resource_id: str, http_method: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod`
- **Returns (parsed)**: `Integration`
- **Returns (raw)**: `ApiResult[Integration, GetIntegrationErrorBody]`
- **Error**: `GetIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Integration` | `aws_api_gateway/models/integration.py` |
| `GetIntegrationErrorBody` | `aws_api_gateway/errors/get_integration_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.integrations.get_integration_response2

- **Route**: `GET /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_integration_response2(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`, `status_code`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `status_code` — path `statusCode`
- **Returns (parsed)**: `IntegrationResponse`
- **Returns (raw)**: `ApiResult[IntegrationResponse, GetIntegrationResponse2ErrorBody]`
- **Error**: `GetIntegrationResponse2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationResponse` | `aws_api_gateway/models/integration_response.py` |
| `GetIntegrationResponse2ErrorBody` | `aws_api_gateway/errors/get_integration_response2_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.integrations.get_integration_amazon_api_gateway_integrations_api

- **Route**: `GET /v2/apis/{ApiId}/integrations/{IntegrationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_integration_amazon_api_gateway_integrations_api(api_id: str, integration_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `integration_id`
- **Params**: `api_id` — path `ApiId` · `integration_id` — path `IntegrationId`
- **Returns (parsed)**: `GetIntegrationResult`
- **Returns (raw)**: `ApiResult[GetIntegrationResult, GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody]`
- **Error**: `GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIntegrationResult` | `aws_api_gateway/models/get_integration_result.py` |
| `GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody` | `aws_api_gateway/errors/get_integration_amazon_api_gateway_integrations_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.integrations.get_integrations

- **Route**: `GET /v2/apis/{ApiId}/integrations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_integrations(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetIntegrationsResponse`
- **Returns (raw)**: `ApiResult[GetIntegrationsResponse, GetIntegrationsErrorBody]`
- **Error**: `GetIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIntegrationsResponse` | `aws_api_gateway/models/get_integrations_response.py` |
| `GetIntegrationsErrorBody` | `aws_api_gateway/errors/get_integrations_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.integrations.put_integration

- **Route**: `PUT /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_integration(rest_api_id: str, resource_id: str, http_method: str, *, body: RestapisResourcesMethodsHttpMethodIntegrationRequest | RestapisResourcesMethodsHttpMethodIntegrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `body` — JSON body
- **Returns (parsed)**: `Integration`
- **Returns (raw)**: `ApiResult[Integration, PutIntegrationErrorBody]`
- **Error**: `PutIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesMethodsHttpMethodIntegrationRequest` | `aws_api_gateway/models/restapis_resources_methods_http_method_integration_request.py` |
| `RestapisResourcesMethodsHttpMethodIntegrationRequestDict` | `aws_api_gateway/models/restapis_resources_methods_http_method_integration_request.py` |
| `Integration` | `aws_api_gateway/models/integration.py` |
| `PutIntegrationErrorBody` | `aws_api_gateway/errors/put_integration_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.integrations.put_integration_response

- **Route**: `PUT /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_integration_response(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, body: RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`, `status_code`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `status_code` — path `statusCode` · `body` — JSON body
- **Returns (parsed)**: `IntegrationResponse`
- **Returns (raw)**: `ApiResult[IntegrationResponse, PutIntegrationResponseErrorBody]`
- **Error**: `PutIntegrationResponseErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest` | `aws_api_gateway/models/restapis_resources_methods_http_method_integration_responses_status_code_request.py` |
| `RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict` | `aws_api_gateway/models/restapis_resources_methods_http_method_integration_responses_status_code_request.py` |
| `IntegrationResponse` | `aws_api_gateway/models/integration_response.py` |
| `PutIntegrationResponseErrorBody` | `aws_api_gateway/errors/put_integration_response_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.integrations.update_integration

- **Route**: `PATCH /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_integration(rest_api_id: str, resource_id: str, http_method: str, *, body: RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration | RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `body` — JSON body
- **Returns (parsed)**: `Integration`
- **Returns (raw)**: `ApiResult[Integration, UpdateIntegrationErrorBody]`
- **Error**: `UpdateIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration` | `aws_api_gateway/models/restapis_resources_methods_http_method_integration_request_update_integration.py` |
| `RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict` | `aws_api_gateway/models/restapis_resources_methods_http_method_integration_request_update_integration.py` |
| `Integration` | `aws_api_gateway/models/integration.py` |
| `UpdateIntegrationErrorBody` | `aws_api_gateway/errors/update_integration_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.integrations.update_integration_response2

- **Route**: `PATCH /restapis/{restApiId}/resources/{resourceId}/methods/{httpMethod}/integration/responses/{statusCode}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_integration_response2(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, body: RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `resource_id`, `http_method`, `status_code`
- **Params**: `rest_api_id` — path `restApiId` · `resource_id` — path `resourceId` · `http_method` — path `httpMethod` · `status_code` — path `statusCode` · `body` — JSON body
- **Returns (parsed)**: `IntegrationResponse`
- **Returns (raw)**: `ApiResult[IntegrationResponse, UpdateIntegrationResponse2ErrorBody]`
- **Error**: `UpdateIntegrationResponse2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd` | `aws_api_gateway/models/restapis_resources_methods_http_method_integration_responses_status_code_request_variant_sxpihd.py` |
| `RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict` | `aws_api_gateway/models/restapis_resources_methods_http_method_integration_responses_status_code_request_variant_sxpihd.py` |
| `IntegrationResponse` | `aws_api_gateway/models/integration_response.py` |
| `UpdateIntegrationResponse2ErrorBody` | `aws_api_gateway/errors/update_integration_response2_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.integrations.update_integration_amazon_api_gateway_integrations_api

- **Route**: `PATCH /v2/apis/{ApiId}/integrations/{IntegrationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_integration_amazon_api_gateway_integrations_api(api_id: str, integration_id: str, *, body: V2ApisIntegrationsRequestUpdateIntegration | V2ApisIntegrationsRequestUpdateIntegrationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `integration_id`
- **Params**: `api_id` — path `ApiId` · `integration_id` — path `IntegrationId` · `body` — JSON body
- **Returns (parsed)**: `UpdateIntegrationResult`
- **Returns (raw)**: `ApiResult[UpdateIntegrationResult, UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody]`
- **Error**: `UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisIntegrationsRequestUpdateIntegration` | `aws_api_gateway/models/v2_apis_integrations_request_update_integration.py` |
| `V2ApisIntegrationsRequestUpdateIntegrationDict` | `aws_api_gateway/models/v2_apis_integrations_request_update_integration.py` |
| `UpdateIntegrationResult` | `aws_api_gateway/models/update_integration_result.py` |
| `UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody` | `aws_api_gateway/errors/update_integration_amazon_api_gateway_integrations_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

