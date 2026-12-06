<!-- Generated file — do not edit; regenerated with the SDK. -->

# DeploymentsApi — operations

Accessor: `client.deployments_api` · Source: `aws_api_gateway/apis/deployments_api.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.deployments_api.create_deployment

- **Route**: `POST /restapis/{restApiId}/deployments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_deployment(rest_api_id: str, *, body: RestapisDeploymentsRequest | RestapisDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `body` — JSON body
- **Returns (parsed)**: `Deployment`
- **Returns (raw)**: `ApiResult[Deployment, CreateDeploymentErrorBody]`
- **Error**: `CreateDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisDeploymentsRequest` | `aws_api_gateway/models/restapis_deployments_request.py` |
| `RestapisDeploymentsRequestDict` | `aws_api_gateway/models/restapis_deployments_request.py` |
| `Deployment` | `aws_api_gateway/models/deployment.py` |
| `CreateDeploymentErrorBody` | `aws_api_gateway/errors/create_deployment_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |
| `ServiceUnavailableException` | `aws_api_gateway/models/service_unavailable_exception.py` |

### client.deployments_api.create_deployment_amazon_api_gateway_deployments_api

- **Route**: `POST /v2/apis/{ApiId}/deployments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_deployment_amazon_api_gateway_deployments_api(api_id: str, *, body: V2ApisDeploymentsRequest | V2ApisDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `body` — JSON body
- **Returns (parsed)**: `CreateDeploymentResponse`
- **Returns (raw)**: `ApiResult[CreateDeploymentResponse, CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody]`
- **Error**: `CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisDeploymentsRequest` | `aws_api_gateway/models/v2_apis_deployments_request.py` |
| `V2ApisDeploymentsRequestDict` | `aws_api_gateway/models/v2_apis_deployments_request.py` |
| `CreateDeploymentResponse` | `aws_api_gateway/models/create_deployment_response.py` |
| `CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody` | `aws_api_gateway/errors/create_deployment_amazon_api_gateway_deployments_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.deployments_api.delete_deployment

- **Route**: `DELETE /restapis/{restApiId}/deployments/{deploymentId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_deployment(rest_api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `deployment_id`
- **Params**: `rest_api_id` — path `restApiId` · `deployment_id` — path `deploymentId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDeploymentErrorBody]`
- **Error**: `DeleteDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDeploymentErrorBody` | `aws_api_gateway/errors/delete_deployment_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.deployments_api.delete_deployment_amazon_api_gateway_deployments_api

- **Route**: `DELETE /v2/apis/{ApiId}/deployments/{DeploymentId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_deployment_amazon_api_gateway_deployments_api(api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `deployment_id`
- **Params**: `api_id` — path `ApiId` · `deployment_id` — path `DeploymentId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody]`
- **Error**: `DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody` | `aws_api_gateway/errors/delete_deployment_amazon_api_gateway_deployments_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.deployments_api.get_deployment

- **Route**: `GET /restapis/{restApiId}/deployments/{deploymentId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_deployment(rest_api_id: str, deployment_id: str, *, embed: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `deployment_id`
- **Params**: `rest_api_id` — path `restApiId` · `deployment_id` — path `deploymentId` · `embed` — query
- **Returns (parsed)**: `Deployment`
- **Returns (raw)**: `ApiResult[Deployment, GetDeploymentErrorBody]`
- **Error**: `GetDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deployment` | `aws_api_gateway/models/deployment.py` |
| `GetDeploymentErrorBody` | `aws_api_gateway/errors/get_deployment_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |
| `ServiceUnavailableException` | `aws_api_gateway/models/service_unavailable_exception.py` |

### client.deployments_api.get_deployment_amazon_api_gateway_deployments_api

- **Route**: `GET /v2/apis/{ApiId}/deployments/{DeploymentId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_deployment_amazon_api_gateway_deployments_api(api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `deployment_id`
- **Params**: `api_id` — path `ApiId` · `deployment_id` — path `DeploymentId`
- **Returns (parsed)**: `GetDeploymentResponse`
- **Returns (raw)**: `ApiResult[GetDeploymentResponse, GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody]`
- **Error**: `GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDeploymentResponse` | `aws_api_gateway/models/get_deployment_response.py` |
| `GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody` | `aws_api_gateway/errors/get_deployment_amazon_api_gateway_deployments_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.deployments_api.get_deployments

- **Route**: `GET /restapis/{restApiId}/deployments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_deployments(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`
- **Params**: `rest_api_id` — path `restApiId` · `position` — query · `limit` — query
- **Returns (parsed)**: `Deployments`
- **Returns (raw)**: `ApiResult[Deployments, GetDeploymentsErrorBody]`
- **Error**: `GetDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deployments` | `aws_api_gateway/models/deployments.py` |
| `GetDeploymentsErrorBody` | `aws_api_gateway/errors/get_deployments_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |
| `ServiceUnavailableException` | `aws_api_gateway/models/service_unavailable_exception.py` |

### client.deployments_api.get_deployments_amazon_api_gateway_deployments_api

- **Route**: `GET /v2/apis/{ApiId}/deployments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_deployments_amazon_api_gateway_deployments_api(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetDeploymentsResponse`
- **Returns (raw)**: `ApiResult[GetDeploymentsResponse, GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody]`
- **Error**: `GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDeploymentsResponse` | `aws_api_gateway/models/get_deployments_response.py` |
| `GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody` | `aws_api_gateway/errors/get_deployments_amazon_api_gateway_deployments_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.deployments_api.update_deployment

- **Route**: `PATCH /restapis/{restApiId}/deployments/{deploymentId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_deployment(rest_api_id: str, deployment_id: str, *, body: RestapisDeploymentsRequestUpdateDeployment | RestapisDeploymentsRequestUpdateDeploymentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `deployment_id`
- **Params**: `rest_api_id` — path `restApiId` · `deployment_id` — path `deploymentId` · `body` — JSON body
- **Returns (parsed)**: `Deployment`
- **Returns (raw)**: `ApiResult[Deployment, UpdateDeploymentErrorBody]`
- **Error**: `UpdateDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RestapisDeploymentsRequestUpdateDeployment` | `aws_api_gateway/models/restapis_deployments_request_update_deployment.py` |
| `RestapisDeploymentsRequestUpdateDeploymentDict` | `aws_api_gateway/models/restapis_deployments_request_update_deployment.py` |
| `Deployment` | `aws_api_gateway/models/deployment.py` |
| `UpdateDeploymentErrorBody` | `aws_api_gateway/errors/update_deployment_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |
| `ServiceUnavailableException` | `aws_api_gateway/models/service_unavailable_exception.py` |

### client.deployments_api.update_deployment_amazon_api_gateway_deployments_api

- **Route**: `PATCH /v2/apis/{ApiId}/deployments/{DeploymentId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_deployment_amazon_api_gateway_deployments_api(api_id: str, deployment_id: str, *, body: V2ApisDeploymentsRequestUpdateDeployment | V2ApisDeploymentsRequestUpdateDeploymentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `deployment_id`
- **Params**: `api_id` — path `ApiId` · `deployment_id` — path `DeploymentId` · `body` — JSON body
- **Returns (parsed)**: `UpdateDeploymentResponse`
- **Returns (raw)**: `ApiResult[UpdateDeploymentResponse, UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody]`
- **Error**: `UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ApisDeploymentsRequestUpdateDeployment` | `aws_api_gateway/models/v2_apis_deployments_request_update_deployment.py` |
| `V2ApisDeploymentsRequestUpdateDeploymentDict` | `aws_api_gateway/models/v2_apis_deployments_request_update_deployment.py` |
| `UpdateDeploymentResponse` | `aws_api_gateway/models/update_deployment_response.py` |
| `UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody` | `aws_api_gateway/errors/update_deployment_amazon_api_gateway_deployments_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

