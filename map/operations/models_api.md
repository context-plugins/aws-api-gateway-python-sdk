<!-- Generated file — do not edit; regenerated with the SDK. -->

# ModelsApi — operations

Accessor: `client.models_api` · Source: `aws_api_gateway/apis/models_api.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.models_api.create_model

- **Route**: `POST /restapis/{restApiId}/models`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_model(rest_api_id: str, *, body: RestapisModelsRequest | RestapisModelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `body` — JSON body
- **Returns (parsed)**: `Model`
- **Returns (raw)**: `ApiResult[Model, CreateModelErrorBody]`
- **Error**: `CreateModelErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisModelsRequest` | `aws_api_gateway/models/restapis_models_request.py` |
| `RestapisModelsRequestDict` | `aws_api_gateway/models/restapis_models_request.py` |
| `Model` | `aws_api_gateway/models/model.py` |
| `CreateModelErrorBody` | `aws_api_gateway/errors/create_model_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.models_api.create_model_amazon_api_gateway_models_api

- **Route**: `POST /v2/apis/{ApiId}/models`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_model_amazon_api_gateway_models_api(api_id: str, *, body: V2ApisModelsRequest | V2ApisModelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `body` — JSON body
- **Returns (parsed)**: `CreateModelResponse`
- **Returns (raw)**: `ApiResult[CreateModelResponse, CreateModelAmazonApiGatewayModelsApiErrorBody]`
- **Error**: `CreateModelAmazonApiGatewayModelsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisModelsRequest` | `aws_api_gateway/models/v2_apis_models_request.py` |
| `V2ApisModelsRequestDict` | `aws_api_gateway/models/v2_apis_models_request.py` |
| `CreateModelResponse` | `aws_api_gateway/models/create_model_response.py` |
| `CreateModelAmazonApiGatewayModelsApiErrorBody` | `aws_api_gateway/errors/create_model_amazon_api_gateway_models_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.models_api.delete_model

- **Route**: `DELETE /restapis/{restApiId}/models/{modelName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_model(rest_api_id: str, model_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `model_name`
- **Params**: `rest_api_id` — path `restApiId` · `model_name` — path `modelName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteModelErrorBody]`
- **Error**: `DeleteModelErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteModelErrorBody` | `aws_api_gateway/errors/delete_model_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.models_api.delete_model_amazon_api_gateway_models_api

- **Route**: `DELETE /v2/apis/{ApiId}/models/{ModelId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_model_amazon_api_gateway_models_api(api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `model_id`
- **Params**: `api_id` — path `ApiId` · `model_id` — path `ModelId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteModelAmazonApiGatewayModelsApiErrorBody]`
- **Error**: `DeleteModelAmazonApiGatewayModelsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteModelAmazonApiGatewayModelsApiErrorBody` | `aws_api_gateway/errors/delete_model_amazon_api_gateway_models_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.models_api.get_model

- **Route**: `GET /restapis/{restApiId}/models/{modelName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_model(rest_api_id: str, model_name: str, *, flatten: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `model_name`
- **Params**: `rest_api_id` — path `restApiId` · `model_name` — path `modelName` · `flatten` — query
- **Returns (parsed)**: `Model`
- **Returns (raw)**: `ApiResult[Model, GetModelErrorBody]`
- **Error**: `GetModelErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Model` | `aws_api_gateway/models/model.py` |
| `GetModelErrorBody` | `aws_api_gateway/errors/get_model_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.models_api.get_model_amazon_api_gateway_models_api

- **Route**: `GET /v2/apis/{ApiId}/models/{ModelId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_model_amazon_api_gateway_models_api(api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `model_id`
- **Params**: `api_id` — path `ApiId` · `model_id` — path `ModelId`
- **Returns (parsed)**: `GetModelResponse`
- **Returns (raw)**: `ApiResult[GetModelResponse, GetModelAmazonApiGatewayModelsApiErrorBody]`
- **Error**: `GetModelAmazonApiGatewayModelsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetModelResponse` | `aws_api_gateway/models/get_model_response.py` |
| `GetModelAmazonApiGatewayModelsApiErrorBody` | `aws_api_gateway/errors/get_model_amazon_api_gateway_models_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.models_api.get_models

- **Route**: `GET /restapis/{restApiId}/models`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_models(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `position` — query · `limit` — query
- **Returns (parsed)**: `ModelsModel`
- **Returns (raw)**: `ApiResult[ModelsModel, GetModelsErrorBody]`
- **Error**: `GetModelsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelsModel` | `aws_api_gateway/models/models_model.py` |
| `GetModelsErrorBody` | `aws_api_gateway/errors/get_models_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.models_api.get_models_amazon_api_gateway_models_api

- **Route**: `GET /v2/apis/{ApiId}/models`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_models_amazon_api_gateway_models_api(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetModelsResponse`
- **Returns (raw)**: `ApiResult[GetModelsResponse, GetModelsAmazonApiGatewayModelsApiErrorBody]`
- **Error**: `GetModelsAmazonApiGatewayModelsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetModelsResponse` | `aws_api_gateway/models/get_models_response.py` |
| `GetModelsAmazonApiGatewayModelsApiErrorBody` | `aws_api_gateway/errors/get_models_amazon_api_gateway_models_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.models_api.update_model

- **Route**: `PATCH /restapis/{restApiId}/models/{modelName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_model(rest_api_id: str, model_name: str, *, body: RestapisModelsRequestUpdateModel | RestapisModelsRequestUpdateModelDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `model_name`
- **Params**: `rest_api_id` — path `restApiId` · `model_name` — path `modelName` · `body` — JSON body
- **Returns (parsed)**: `Model`
- **Returns (raw)**: `ApiResult[Model, UpdateModelErrorBody]`
- **Error**: `UpdateModelErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisModelsRequestUpdateModel` | `aws_api_gateway/models/restapis_models_request_update_model.py` |
| `RestapisModelsRequestUpdateModelDict` | `aws_api_gateway/models/restapis_models_request_update_model.py` |
| `Model` | `aws_api_gateway/models/model.py` |
| `UpdateModelErrorBody` | `aws_api_gateway/errors/update_model_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.models_api.update_model_amazon_api_gateway_models_api

- **Route**: `PATCH /v2/apis/{ApiId}/models/{ModelId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_model_amazon_api_gateway_models_api(api_id: str, model_id: str, *, body: V2ApisModelsRequestUpdateModel | V2ApisModelsRequestUpdateModelDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `model_id`
- **Params**: `api_id` — path `ApiId` · `model_id` — path `ModelId` · `body` — JSON body
- **Returns (parsed)**: `UpdateModelResponse`
- **Returns (raw)**: `ApiResult[UpdateModelResponse, UpdateModelAmazonApiGatewayModelsApiErrorBody]`
- **Error**: `UpdateModelAmazonApiGatewayModelsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisModelsRequestUpdateModel` | `aws_api_gateway/models/v2_apis_models_request_update_model.py` |
| `V2ApisModelsRequestUpdateModelDict` | `aws_api_gateway/models/v2_apis_models_request_update_model.py` |
| `UpdateModelResponse` | `aws_api_gateway/models/update_model_response.py` |
| `UpdateModelAmazonApiGatewayModelsApiErrorBody` | `aws_api_gateway/errors/update_model_amazon_api_gateway_models_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

