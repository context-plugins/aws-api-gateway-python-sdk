<!-- Generated file — do not edit; regenerated with the SDK. -->

# BasePathMappingsApi — operations

Accessor: `client.base_path_mappings_api` · Source: `aws_api_gateway/apis/base_path_mappings_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.base_path_mappings_api.create_base_path_mapping

- **Route**: `POST /domainnames/{domainName}/basepathmappings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_base_path_mapping(domain_name: str, *, domain_name_id: str | None = None, body: DomainnamesBasepathmappingsRequest | DomainnamesBasepathmappingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `domainName` · `domain_name_id` — query `domainNameId` · `body` — JSON body
- **Returns (parsed)**: `BasePathMapping`
- **Returns (raw)**: `ApiResult[BasePathMapping, CreateBasePathMappingErrorBody]`
- **Error**: `CreateBasePathMappingErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainnamesBasepathmappingsRequest` | `aws_api_gateway/models/domainnames_basepathmappings_request.py` |
| `DomainnamesBasepathmappingsRequestDict` | `aws_api_gateway/models/domainnames_basepathmappings_request.py` |
| `BasePathMapping` | `aws_api_gateway/models/base_path_mapping.py` |
| `CreateBasePathMappingErrorBody` | `aws_api_gateway/errors/create_base_path_mapping_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.base_path_mappings_api.delete_base_path_mapping

- **Route**: `DELETE /domainnames/{domainName}/basepathmappings/{basePath}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_base_path_mapping(domain_name: str, base_path: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `base_path`
- **Params**: `domain_name` — path `domainName` · `base_path` — path `basePath` · `domain_name_id` — query `domainNameId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteBasePathMappingErrorBody]`
- **Error**: `DeleteBasePathMappingErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBasePathMappingErrorBody` | `aws_api_gateway/errors/delete_base_path_mapping_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.base_path_mappings_api.get_base_path_mapping

- **Route**: `GET /domainnames/{domainName}/basepathmappings/{basePath}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_base_path_mapping(domain_name: str, base_path: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `base_path`
- **Params**: `domain_name` — path `domainName` · `base_path` — path `basePath` · `domain_name_id` — query `domainNameId`
- **Returns (parsed)**: `BasePathMapping`
- **Returns (raw)**: `ApiResult[BasePathMapping, GetBasePathMappingErrorBody]`
- **Error**: `GetBasePathMappingErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BasePathMapping` | `aws_api_gateway/models/base_path_mapping.py` |
| `GetBasePathMappingErrorBody` | `aws_api_gateway/errors/get_base_path_mapping_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.base_path_mappings_api.get_base_path_mappings

- **Route**: `GET /domainnames/{domainName}/basepathmappings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_base_path_mappings(domain_name: str, *, domain_name_id: str | None = None, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `domainName` · `domain_name_id` — query `domainNameId` · `position` — query · `limit` — query
- **Returns (parsed)**: `BasePathMappings`
- **Returns (raw)**: `ApiResult[BasePathMappings, GetBasePathMappingsErrorBody]`
- **Error**: `GetBasePathMappingsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BasePathMappings` | `aws_api_gateway/models/base_path_mappings.py` |
| `GetBasePathMappingsErrorBody` | `aws_api_gateway/errors/get_base_path_mappings_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.base_path_mappings_api.update_base_path_mapping

- **Route**: `PATCH /domainnames/{domainName}/basepathmappings/{basePath}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_base_path_mapping(domain_name: str, base_path: str, *, domain_name_id: str | None = None, body: DomainnamesBasepathmappingsRequestUpdateBasePathMapping | DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `base_path`
- **Params**: `domain_name` — path `domainName` · `base_path` — path `basePath` · `domain_name_id` — query `domainNameId` · `body` — JSON body
- **Returns (parsed)**: `BasePathMapping`
- **Returns (raw)**: `ApiResult[BasePathMapping, UpdateBasePathMappingErrorBody]`
- **Error**: `UpdateBasePathMappingErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainnamesBasepathmappingsRequestUpdateBasePathMapping` | `aws_api_gateway/models/domainnames_basepathmappings_request_update_base_path_mapping.py` |
| `DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict` | `aws_api_gateway/models/domainnames_basepathmappings_request_update_base_path_mapping.py` |
| `BasePathMapping` | `aws_api_gateway/models/base_path_mapping.py` |
| `UpdateBasePathMappingErrorBody` | `aws_api_gateway/errors/update_base_path_mapping_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

