<!-- Generated file — do not edit; regenerated with the SDK. -->

# Integrationresponses — operations

Accessor: `client.integrationresponses` · Source: `aws_api_gateway/apis/integrationresponses.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.integrationresponses.create_integration_response

- **Route**: `POST /v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_integration_response(api_id: str, integration_id: str, *, body: V2ApisIntegrationsIntegrationresponsesRequest | V2ApisIntegrationsIntegrationresponsesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `integration_id`
- **Params**: `api_id` — path `ApiId` · `integration_id` — path `IntegrationId` · `body` — JSON body
- **Returns (parsed)**: `CreateIntegrationResponseResponse`
- **Returns (raw)**: `ApiResult[CreateIntegrationResponseResponse, CreateIntegrationResponseErrorBody]`
- **Error**: `CreateIntegrationResponseErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisIntegrationsIntegrationresponsesRequest` | `aws_api_gateway/models/v2_apis_integrations_integrationresponses_request.py` |
| `V2ApisIntegrationsIntegrationresponsesRequestDict` | `aws_api_gateway/models/v2_apis_integrations_integrationresponses_request.py` |
| `CreateIntegrationResponseResponse` | `aws_api_gateway/models/create_integration_response_response.py` |
| `CreateIntegrationResponseErrorBody` | `aws_api_gateway/errors/create_integration_response_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.integrationresponses.delete_integration_response

- **Route**: `DELETE /v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_integration_response(api_id: str, integration_id: str, integration_response_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `integration_id`, `integration_response_id`
- **Params**: `api_id` — path `ApiId` · `integration_id` — path `IntegrationId` · `integration_response_id` — path `IntegrationResponseId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteIntegrationResponseErrorBody]`
- **Error**: `DeleteIntegrationResponseErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIntegrationResponseErrorBody` | `aws_api_gateway/errors/delete_integration_response_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.integrationresponses.get_integration_response

- **Route**: `GET /v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_integration_response(api_id: str, integration_id: str, integration_response_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `integration_id`, `integration_response_id`
- **Params**: `api_id` — path `ApiId` · `integration_id` — path `IntegrationId` · `integration_response_id` — path `IntegrationResponseId`
- **Returns (parsed)**: `GetIntegrationResponseResponse`
- **Returns (raw)**: `ApiResult[GetIntegrationResponseResponse, GetIntegrationResponseErrorBody]`
- **Error**: `GetIntegrationResponseErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIntegrationResponseResponse` | `aws_api_gateway/models/get_integration_response_response.py` |
| `GetIntegrationResponseErrorBody` | `aws_api_gateway/errors/get_integration_response_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.integrationresponses.get_integration_responses

- **Route**: `GET /v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_integration_responses(api_id: str, integration_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `integration_id`
- **Params**: `api_id` — path `ApiId` · `integration_id` — path `IntegrationId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetIntegrationResponsesResponse`
- **Returns (raw)**: `ApiResult[GetIntegrationResponsesResponse, GetIntegrationResponsesErrorBody]`
- **Error**: `GetIntegrationResponsesErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIntegrationResponsesResponse` | `aws_api_gateway/models/get_integration_responses_response.py` |
| `GetIntegrationResponsesErrorBody` | `aws_api_gateway/errors/get_integration_responses_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.integrationresponses.update_integration_response

- **Route**: `PATCH /v2/apis/{ApiId}/integrations/{IntegrationId}/integrationresponses/{IntegrationResponseId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_integration_response(api_id: str, integration_id: str, integration_response_id: str, *, body: V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest | V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `integration_id`, `integration_response_id`
- **Params**: `api_id` — path `ApiId` · `integration_id` — path `IntegrationId` · `integration_response_id` — path `IntegrationResponseId` · `body` — JSON body
- **Returns (parsed)**: `UpdateIntegrationResponseResponse`
- **Returns (raw)**: `ApiResult[UpdateIntegrationResponseResponse, UpdateIntegrationResponseErrorBody]`
- **Error**: `UpdateIntegrationResponseErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest` | `aws_api_gateway/models/v2_apis_integrations_integrationresponses_integration_response_id_request.py` |
| `V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict` | `aws_api_gateway/models/v2_apis_integrations_integrationresponses_integration_response_id_request.py` |
| `UpdateIntegrationResponseResponse` | `aws_api_gateway/models/update_integration_response_response.py` |
| `UpdateIntegrationResponseErrorBody` | `aws_api_gateway/errors/update_integration_response_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

