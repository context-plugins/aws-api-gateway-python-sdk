<!-- Generated file — do not edit; regenerated with the SDK. -->

# RequestValidatorsApi — operations

Accessor: `client.request_validators_api` · Source: `aws_api_gateway/apis/request_validators_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.request_validators_api.create_request_validator

- **Route**: `POST /restapis/{restApiId}/requestvalidators`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_request_validator(rest_api_id: str, *, body: RestapisRequestvalidatorsRequest | RestapisRequestvalidatorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `body` — JSON body
- **Returns (parsed)**: `RequestValidator`
- **Returns (raw)**: `ApiResult[RequestValidator, CreateRequestValidatorErrorBody]`
- **Error**: `CreateRequestValidatorErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisRequestvalidatorsRequest` | `aws_api_gateway/models/restapis_requestvalidators_request.py` |
| `RestapisRequestvalidatorsRequestDict` | `aws_api_gateway/models/restapis_requestvalidators_request.py` |
| `RequestValidator` | `aws_api_gateway/models/request_validator.py` |
| `CreateRequestValidatorErrorBody` | `aws_api_gateway/errors/create_request_validator_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.request_validators_api.delete_request_validator

- **Route**: `DELETE /restapis/{restApiId}/requestvalidators/{requestValidatorId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_request_validator(rest_api_id: str, request_validator_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `request_validator_id`
- **Params**: `rest_api_id` — path `restApiId` · `request_validator_id` — path `requestValidatorId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRequestValidatorErrorBody]`
- **Error**: `DeleteRequestValidatorErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRequestValidatorErrorBody` | `aws_api_gateway/errors/delete_request_validator_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.request_validators_api.get_request_validator

- **Route**: `GET /restapis/{restApiId}/requestvalidators/{requestValidatorId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_request_validator(rest_api_id: str, request_validator_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `request_validator_id`
- **Params**: `rest_api_id` — path `restApiId` · `request_validator_id` — path `requestValidatorId`
- **Returns (parsed)**: `RequestValidator`
- **Returns (raw)**: `ApiResult[RequestValidator, GetRequestValidatorErrorBody]`
- **Error**: `GetRequestValidatorErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RequestValidator` | `aws_api_gateway/models/request_validator.py` |
| `GetRequestValidatorErrorBody` | `aws_api_gateway/errors/get_request_validator_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.request_validators_api.get_request_validators

- **Route**: `GET /restapis/{restApiId}/requestvalidators`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_request_validators(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `position` — query · `limit` — query
- **Returns (parsed)**: `RequestValidators`
- **Returns (raw)**: `ApiResult[RequestValidators, GetRequestValidatorsErrorBody]`
- **Error**: `GetRequestValidatorsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RequestValidators` | `aws_api_gateway/models/request_validators.py` |
| `GetRequestValidatorsErrorBody` | `aws_api_gateway/errors/get_request_validators_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.request_validators_api.update_request_validator

- **Route**: `PATCH /restapis/{restApiId}/requestvalidators/{requestValidatorId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_request_validator(rest_api_id: str, request_validator_id: str, *, body: RestapisRequestvalidatorsRequestUpdateRequestValidator | RestapisRequestvalidatorsRequestUpdateRequestValidatorDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `request_validator_id`
- **Params**: `rest_api_id` — path `restApiId` · `request_validator_id` — path `requestValidatorId` · `body` — JSON body
- **Returns (parsed)**: `RequestValidator`
- **Returns (raw)**: `ApiResult[RequestValidator, UpdateRequestValidatorErrorBody]`
- **Error**: `UpdateRequestValidatorErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisRequestvalidatorsRequestUpdateRequestValidator` | `aws_api_gateway/models/restapis_requestvalidators_request_update_request_validator.py` |
| `RestapisRequestvalidatorsRequestUpdateRequestValidatorDict` | `aws_api_gateway/models/restapis_requestvalidators_request_update_request_validator.py` |
| `RequestValidator` | `aws_api_gateway/models/request_validator.py` |
| `UpdateRequestValidatorErrorBody` | `aws_api_gateway/errors/update_request_validator_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

