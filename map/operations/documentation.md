<!-- Generated file — do not edit; regenerated with the SDK. -->

# Documentation — operations

Accessor: `client.documentation` · Source: `aws_api_gateway/apis/documentation.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.documentation.create_documentation_part

- **Route**: `POST /restapis/{restApiId}/documentation/parts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_documentation_part(rest_api_id: str, *, body: RestapisDocumentationPartsRequest | RestapisDocumentationPartsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `body` — JSON body
- **Returns (parsed)**: `DocumentationPart`
- **Returns (raw)**: `ApiResult[DocumentationPart, CreateDocumentationPartErrorBody]`
- **Error**: `CreateDocumentationPartErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisDocumentationPartsRequest` | `aws_api_gateway/models/restapis_documentation_parts_request.py` |
| `RestapisDocumentationPartsRequestDict` | `aws_api_gateway/models/restapis_documentation_parts_request.py` |
| `DocumentationPart` | `aws_api_gateway/models/documentation_part.py` |
| `CreateDocumentationPartErrorBody` | `aws_api_gateway/errors/create_documentation_part_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.documentation.create_documentation_version

- **Route**: `POST /restapis/{restApiId}/documentation/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_documentation_version(rest_api_id: str, *, body: RestapisDocumentationVersionsRequest | RestapisDocumentationVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `body` — JSON body
- **Returns (parsed)**: `DocumentationVersion`
- **Returns (raw)**: `ApiResult[DocumentationVersion, CreateDocumentationVersionErrorBody]`
- **Error**: `CreateDocumentationVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisDocumentationVersionsRequest` | `aws_api_gateway/models/restapis_documentation_versions_request.py` |
| `RestapisDocumentationVersionsRequestDict` | `aws_api_gateway/models/restapis_documentation_versions_request.py` |
| `DocumentationVersion` | `aws_api_gateway/models/documentation_version.py` |
| `CreateDocumentationVersionErrorBody` | `aws_api_gateway/errors/create_documentation_version_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.documentation.delete_documentation_part

- **Route**: `DELETE /restapis/{restApiId}/documentation/parts/{documentationPartId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_documentation_part(rest_api_id: str, documentation_part_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `documentation_part_id`
- **Params**: `rest_api_id` — path `restApiId` · `documentation_part_id` — path `documentationPartId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDocumentationPartErrorBody]`
- **Error**: `DeleteDocumentationPartErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDocumentationPartErrorBody` | `aws_api_gateway/errors/delete_documentation_part_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.documentation.delete_documentation_version

- **Route**: `DELETE /restapis/{restApiId}/documentation/versions/{documentationVersion}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_documentation_version(rest_api_id: str, documentation_version: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `documentation_version`
- **Params**: `rest_api_id` — path `restApiId` · `documentation_version` — path `documentationVersion`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDocumentationVersionErrorBody]`
- **Error**: `DeleteDocumentationVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDocumentationVersionErrorBody` | `aws_api_gateway/errors/delete_documentation_version_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.documentation.get_documentation_part

- **Route**: `GET /restapis/{restApiId}/documentation/parts/{documentationPartId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_documentation_part(rest_api_id: str, documentation_part_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `documentation_part_id`
- **Params**: `rest_api_id` — path `restApiId` · `documentation_part_id` — path `documentationPartId`
- **Returns (parsed)**: `DocumentationPart`
- **Returns (raw)**: `ApiResult[DocumentationPart, GetDocumentationPartErrorBody]`
- **Error**: `GetDocumentationPartErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DocumentationPart` | `aws_api_gateway/models/documentation_part.py` |
| `GetDocumentationPartErrorBody` | `aws_api_gateway/errors/get_documentation_part_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.documentation.get_documentation_parts

- **Route**: `GET /restapis/{restApiId}/documentation/parts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_documentation_parts(rest_api_id: str, *, type_: TypeGetDocumentationPartsOrStr | None = None, name: str | None = None, path: str | None = None, position: str | None = None, limit: int | None = None, location_status: LocationStatusOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `type_` — query `type` · `name` — query · `path` — query · `position` — query · `limit` — query · `location_status` — query `locationStatus`
- **Returns (parsed)**: `DocumentationParts`
- **Returns (raw)**: `ApiResult[DocumentationParts, GetDocumentationPartsErrorBody]`
- **Error**: `GetDocumentationPartsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeGetDocumentationPartsOrStr` | `aws_api_gateway/models/enums/type_get_documentation_parts.py` |
| `LocationStatusOrStr` | `aws_api_gateway/models/enums/location_status.py` |
| `DocumentationParts` | `aws_api_gateway/models/documentation_parts.py` |
| `GetDocumentationPartsErrorBody` | `aws_api_gateway/errors/get_documentation_parts_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.documentation.get_documentation_version

- **Route**: `GET /restapis/{restApiId}/documentation/versions/{documentationVersion}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_documentation_version(rest_api_id: str, documentation_version: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `documentation_version`
- **Params**: `rest_api_id` — path `restApiId` · `documentation_version` — path `documentationVersion`
- **Returns (parsed)**: `DocumentationVersion`
- **Returns (raw)**: `ApiResult[DocumentationVersion, GetDocumentationVersionErrorBody]`
- **Error**: `GetDocumentationVersionErrorBody` — **Case A (typed)**
- **Error arms**: `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DocumentationVersion` | `aws_api_gateway/models/documentation_version.py` |
| `GetDocumentationVersionErrorBody` | `aws_api_gateway/errors/get_documentation_version_error.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.documentation.get_documentation_versions

- **Route**: `GET /restapis/{restApiId}/documentation/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_documentation_versions(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `position` — query · `limit` — query
- **Returns (parsed)**: `DocumentationVersions`
- **Returns (raw)**: `ApiResult[DocumentationVersions, GetDocumentationVersionsErrorBody]`
- **Error**: `GetDocumentationVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DocumentationVersions` | `aws_api_gateway/models/documentation_versions.py` |
| `GetDocumentationVersionsErrorBody` | `aws_api_gateway/errors/get_documentation_versions_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.documentation.import_documentation_parts

- **Route**: `PUT /restapis/{restApiId}/documentation/parts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_documentation_parts(rest_api_id: str, *, mode: ModeOrStr | None = None, failonwarnings: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `mode` — query · `failonwarnings` — query · `body` — JSON body
- **Returns (parsed)**: `DocumentationPartIds`
- **Returns (raw)**: `ApiResult[DocumentationPartIds, ImportDocumentationPartsErrorBody]`
- **Error**: `ImportDocumentationPartsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModeOrStr` | `aws_api_gateway/models/enums/mode.py` |
| `DocumentationPartIds` | `aws_api_gateway/models/documentation_part_ids.py` |
| `ImportDocumentationPartsErrorBody` | `aws_api_gateway/errors/import_documentation_parts_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.documentation.update_documentation_part

- **Route**: `PATCH /restapis/{restApiId}/documentation/parts/{documentationPartId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_documentation_part(rest_api_id: str, documentation_part_id: str, *, body: RestapisDocumentationPartsRequestUpdateDocumentationPart | RestapisDocumentationPartsRequestUpdateDocumentationPartDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `documentation_part_id`
- **Params**: `rest_api_id` — path `restApiId` · `documentation_part_id` — path `documentationPartId` · `body` — JSON body
- **Returns (parsed)**: `DocumentationPart`
- **Returns (raw)**: `ApiResult[DocumentationPart, UpdateDocumentationPartErrorBody]`
- **Error**: `UpdateDocumentationPartErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisDocumentationPartsRequestUpdateDocumentationPart` | `aws_api_gateway/models/restapis_documentation_parts_request_update_documentation_part.py` |
| `RestapisDocumentationPartsRequestUpdateDocumentationPartDict` | `aws_api_gateway/models/restapis_documentation_parts_request_update_documentation_part.py` |
| `DocumentationPart` | `aws_api_gateway/models/documentation_part.py` |
| `UpdateDocumentationPartErrorBody` | `aws_api_gateway/errors/update_documentation_part_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.documentation.update_documentation_version

- **Route**: `PATCH /restapis/{restApiId}/documentation/versions/{documentationVersion}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_documentation_version(rest_api_id: str, documentation_version: str, *, body: RestapisDocumentationVersionsRequestUpdateDocumentationVersion | RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `documentation_version`
- **Params**: `rest_api_id` — path `restApiId` · `documentation_version` — path `documentationVersion` · `body` — JSON body
- **Returns (parsed)**: `DocumentationVersion`
- **Returns (raw)**: `ApiResult[DocumentationVersion, UpdateDocumentationVersionErrorBody]`
- **Error**: `UpdateDocumentationVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisDocumentationVersionsRequestUpdateDocumentationVersion` | `aws_api_gateway/models/restapis_documentation_versions_request_update_documentation_version.py` |
| `RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict` | `aws_api_gateway/models/restapis_documentation_versions_request_update_documentation_version.py` |
| `DocumentationVersion` | `aws_api_gateway/models/documentation_version.py` |
| `UpdateDocumentationVersionErrorBody` | `aws_api_gateway/errors/update_documentation_version_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

