<!-- Generated file — do not edit; regenerated with the SDK. -->

# StagesApi — operations

Accessor: `client.stages_api` · Source: `aws_api_gateway/apis/stages_api.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stages_api.create_stage

- **Route**: `POST /restapis/{restApiId}/stages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_stage(rest_api_id: str, *, body: RestapisStagesRequest | RestapisStagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `body` — JSON body
- **Returns (parsed)**: `Stage`
- **Returns (raw)**: `ApiResult[Stage, CreateStageErrorBody]`
- **Error**: `CreateStageErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisStagesRequest` | `aws_api_gateway/models/restapis_stages_request.py` |
| `RestapisStagesRequestDict` | `aws_api_gateway/models/restapis_stages_request.py` |
| `Stage` | `aws_api_gateway/models/stage.py` |
| `CreateStageErrorBody` | `aws_api_gateway/errors/create_stage_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.stages_api.create_stage_amazon_api_gateway_stages_api

- **Route**: `POST /v2/apis/{ApiId}/stages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_stage_amazon_api_gateway_stages_api(api_id: str, *, body: V2ApisStagesRequest | V2ApisStagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `body` — JSON body
- **Returns (parsed)**: `CreateStageResponse`
- **Returns (raw)**: `ApiResult[CreateStageResponse, CreateStageAmazonApiGatewayStagesApiErrorBody]`
- **Error**: `CreateStageAmazonApiGatewayStagesApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisStagesRequest` | `aws_api_gateway/models/v2_apis_stages_request.py` |
| `V2ApisStagesRequestDict` | `aws_api_gateway/models/v2_apis_stages_request.py` |
| `CreateStageResponse` | `aws_api_gateway/models/create_stage_response.py` |
| `CreateStageAmazonApiGatewayStagesApiErrorBody` | `aws_api_gateway/errors/create_stage_amazon_api_gateway_stages_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.stages_api.delete_stage

- **Route**: `DELETE /restapis/{restApiId}/stages/{stageName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_stage(rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `stage_name`
- **Params**: `rest_api_id` — path `restApiId` · `stage_name` — path `stageName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteStageErrorBody]`
- **Error**: `DeleteStageErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStageErrorBody` | `aws_api_gateway/errors/delete_stage_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.stages_api.delete_stage_amazon_api_gateway_stages_api

- **Route**: `DELETE /v2/apis/{ApiId}/stages/{StageName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_stage_amazon_api_gateway_stages_api(api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `stage_name`
- **Params**: `api_id` — path `ApiId` · `stage_name` — path `StageName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteStageAmazonApiGatewayStagesApiErrorBody]`
- **Error**: `DeleteStageAmazonApiGatewayStagesApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStageAmazonApiGatewayStagesApiErrorBody` | `aws_api_gateway/errors/delete_stage_amazon_api_gateway_stages_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.stages_api.get_stage

- **Route**: `GET /restapis/{restApiId}/stages/{stageName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_stage(rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `stage_name`
- **Params**: `rest_api_id` — path `restApiId` · `stage_name` — path `stageName`
- **Returns (parsed)**: `Stage`
- **Returns (raw)**: `ApiResult[Stage, GetStageErrorBody]`
- **Error**: `GetStageErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Stage` | `aws_api_gateway/models/stage.py` |
| `GetStageErrorBody` | `aws_api_gateway/errors/get_stage_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.stages_api.get_stage_amazon_api_gateway_stages_api

- **Route**: `GET /v2/apis/{ApiId}/stages/{StageName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_stage_amazon_api_gateway_stages_api(api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `stage_name`
- **Params**: `api_id` — path `ApiId` · `stage_name` — path `StageName`
- **Returns (parsed)**: `GetStageResponse`
- **Returns (raw)**: `ApiResult[GetStageResponse, GetStageAmazonApiGatewayStagesApiErrorBody]`
- **Error**: `GetStageAmazonApiGatewayStagesApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStageResponse` | `aws_api_gateway/models/get_stage_response.py` |
| `GetStageAmazonApiGatewayStagesApiErrorBody` | `aws_api_gateway/errors/get_stage_amazon_api_gateway_stages_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.stages_api.get_stages

- **Route**: `GET /restapis/{restApiId}/stages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_stages(rest_api_id: str, *, deployment_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `deployment_id` — query `deploymentId`
- **Returns (parsed)**: `Stages`
- **Returns (raw)**: `ApiResult[Stages, GetStagesErrorBody]`
- **Error**: `GetStagesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Stages` | `aws_api_gateway/models/stages.py` |
| `GetStagesErrorBody` | `aws_api_gateway/errors/get_stages_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.stages_api.get_stages_amazon_api_gateway_stages_api

- **Route**: `GET /v2/apis/{ApiId}/stages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_stages_amazon_api_gateway_stages_api(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetStagesResponse`
- **Returns (raw)**: `ApiResult[GetStagesResponse, GetStagesAmazonApiGatewayStagesApiErrorBody]`
- **Error**: `GetStagesAmazonApiGatewayStagesApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStagesResponse` | `aws_api_gateway/models/get_stages_response.py` |
| `GetStagesAmazonApiGatewayStagesApiErrorBody` | `aws_api_gateway/errors/get_stages_amazon_api_gateway_stages_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.stages_api.update_stage

- **Route**: `PATCH /restapis/{restApiId}/stages/{stageName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_stage(rest_api_id: str, stage_name: str, *, body: RestapisStagesRequestUpdateStage | RestapisStagesRequestUpdateStageDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `stage_name`
- **Params**: `rest_api_id` — path `restApiId` · `stage_name` — path `stageName` · `body` — JSON body
- **Returns (parsed)**: `Stage`
- **Returns (raw)**: `ApiResult[Stage, UpdateStageErrorBody]`
- **Error**: `UpdateStageErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisStagesRequestUpdateStage` | `aws_api_gateway/models/restapis_stages_request_update_stage.py` |
| `RestapisStagesRequestUpdateStageDict` | `aws_api_gateway/models/restapis_stages_request_update_stage.py` |
| `Stage` | `aws_api_gateway/models/stage.py` |
| `UpdateStageErrorBody` | `aws_api_gateway/errors/update_stage_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.stages_api.update_stage_amazon_api_gateway_stages_api

- **Route**: `PATCH /v2/apis/{ApiId}/stages/{StageName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_stage_amazon_api_gateway_stages_api(api_id: str, stage_name: str, *, body: V2ApisStagesRequestUpdateStage | V2ApisStagesRequestUpdateStageDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `stage_name`
- **Params**: `api_id` — path `ApiId` · `stage_name` — path `StageName` · `body` — JSON body
- **Returns (parsed)**: `UpdateStageResponse`
- **Returns (raw)**: `ApiResult[UpdateStageResponse, UpdateStageAmazonApiGatewayStagesApiErrorBody]`
- **Error**: `UpdateStageAmazonApiGatewayStagesApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisStagesRequestUpdateStage` | `aws_api_gateway/models/v2_apis_stages_request_update_stage.py` |
| `V2ApisStagesRequestUpdateStageDict` | `aws_api_gateway/models/v2_apis_stages_request_update_stage.py` |
| `UpdateStageResponse` | `aws_api_gateway/models/update_stage_response.py` |
| `UpdateStageAmazonApiGatewayStagesApiErrorBody` | `aws_api_gateway/errors/update_stage_amazon_api_gateway_stages_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

