<!-- Generated file — do not edit; regenerated with the SDK. -->

# Apimappings — operations

Accessor: `client.apimappings` · Source: `aws_api_gateway/apis/apimappings.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.apimappings.create_api_mapping

- **Route**: `POST /v2/domainnames/{DomainName}/apimappings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_api_mapping(domain_name: str, *, body: V2DomainnamesApimappingsRequest | V2DomainnamesApimappingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `CreateApiMappingResponse`
- **Returns (raw)**: `ApiResult[CreateApiMappingResponse, CreateApiMappingErrorBody]`
- **Error**: `CreateApiMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainnamesApimappingsRequest` | `aws_api_gateway/models/v2_domainnames_apimappings_request.py` |
| `V2DomainnamesApimappingsRequestDict` | `aws_api_gateway/models/v2_domainnames_apimappings_request.py` |
| `CreateApiMappingResponse` | `aws_api_gateway/models/create_api_mapping_response.py` |
| `CreateApiMappingErrorBody` | `aws_api_gateway/errors/create_api_mapping_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.apimappings.delete_api_mapping

- **Route**: `DELETE /v2/domainnames/{DomainName}/apimappings/{ApiMappingId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_api_mapping(api_mapping_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_mapping_id`, `domain_name`
- **Params**: `api_mapping_id` — path `ApiMappingId` · `domain_name` — path `DomainName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteApiMappingErrorBody]`
- **Error**: `DeleteApiMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApiMappingErrorBody` | `aws_api_gateway/errors/delete_api_mapping_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.apimappings.get_api_mapping

- **Route**: `GET /v2/domainnames/{DomainName}/apimappings/{ApiMappingId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_api_mapping(api_mapping_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_mapping_id`, `domain_name`
- **Params**: `api_mapping_id` — path `ApiMappingId` · `domain_name` — path `DomainName`
- **Returns (parsed)**: `GetApiMappingResponse`
- **Returns (raw)**: `ApiResult[GetApiMappingResponse, GetApiMappingErrorBody]`
- **Error**: `GetApiMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetApiMappingResponse` | `aws_api_gateway/models/get_api_mapping_response.py` |
| `GetApiMappingErrorBody` | `aws_api_gateway/errors/get_api_mapping_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.apimappings.get_api_mappings

- **Route**: `GET /v2/domainnames/{DomainName}/apimappings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_api_mappings(domain_name: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetApiMappingsResponse`
- **Returns (raw)**: `ApiResult[GetApiMappingsResponse, GetApiMappingsErrorBody]`
- **Error**: `GetApiMappingsErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetApiMappingsResponse` | `aws_api_gateway/models/get_api_mappings_response.py` |
| `GetApiMappingsErrorBody` | `aws_api_gateway/errors/get_api_mappings_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.apimappings.update_api_mapping

- **Route**: `PATCH /v2/domainnames/{DomainName}/apimappings/{ApiMappingId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_api_mapping(api_mapping_id: str, domain_name: str, *, body: V2DomainnamesApimappingsRequestUpdateApiMapping | V2DomainnamesApimappingsRequestUpdateApiMappingDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_mapping_id`, `domain_name`
- **Params**: `api_mapping_id` — path `ApiMappingId` · `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateApiMappingResponse`
- **Returns (raw)**: `ApiResult[UpdateApiMappingResponse, UpdateApiMappingErrorBody]`
- **Error**: `UpdateApiMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2DomainnamesApimappingsRequestUpdateApiMapping` | `aws_api_gateway/models/v2_domainnames_apimappings_request_update_api_mapping.py` |
| `V2DomainnamesApimappingsRequestUpdateApiMappingDict` | `aws_api_gateway/models/v2_domainnames_apimappings_request_update_api_mapping.py` |
| `UpdateApiMappingResponse` | `aws_api_gateway/models/update_api_mapping_response.py` |
| `UpdateApiMappingErrorBody` | `aws_api_gateway/errors/update_api_mapping_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

