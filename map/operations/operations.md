<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `aws_api_gateway/apis/operations.py` · 19 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.delete_access_log_settings

- **Route**: `DELETE /v2/apis/{ApiId}/stages/{StageName}/accesslogsettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_access_log_settings(api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `stage_name`
- **Params**: `api_id` — path `ApiId` · `stage_name` — path `StageName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteAccessLogSettingsErrorBody]`
- **Error**: `DeleteAccessLogSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccessLogSettingsErrorBody` | `aws_api_gateway/errors/delete_access_log_settings_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.operations.delete_cors_configuration

- **Route**: `DELETE /v2/apis/{ApiId}/cors`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_cors_configuration(api_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`
- **Params**: `api_id` — path `ApiId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteCorsConfigurationErrorBody]`
- **Error**: `DeleteCorsConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCorsConfigurationErrorBody` | `aws_api_gateway/errors/delete_cors_configuration_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.operations.delete_route_request_parameter

- **Route**: `DELETE /v2/apis/{ApiId}/routes/{RouteId}/requestparameters/{RequestParameterKey}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_route_request_parameter(api_id: str, request_parameter_key: str, route_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `request_parameter_key`, `route_id`
- **Params**: `api_id` — path `ApiId` · `request_parameter_key` — path `RequestParameterKey` · `route_id` — path `RouteId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRouteRequestParameterErrorBody]`
- **Error**: `DeleteRouteRequestParameterErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRouteRequestParameterErrorBody` | `aws_api_gateway/errors/delete_route_request_parameter_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.operations.delete_route_settings

- **Route**: `DELETE /v2/apis/{ApiId}/stages/{StageName}/routesettings/{RouteKey}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_route_settings(api_id: str, route_key: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `route_key`, `stage_name`
- **Params**: `api_id` — path `ApiId` · `route_key` — path `RouteKey` · `stage_name` — path `StageName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRouteSettingsErrorBody]`
- **Error**: `DeleteRouteSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRouteSettingsErrorBody` | `aws_api_gateway/errors/delete_route_settings_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.operations.disable_portal

- **Route**: `DELETE /v2/portals/{PortalId}/publish`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_portal(portal_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_id`
- **Params**: `portal_id` — path `PortalId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisablePortalErrorBody]`
- **Error**: `DisablePortalErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisablePortalErrorBody` | `aws_api_gateway/errors/disable_portal_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.operations.export_api

- **Route**: `GET /v2/apis/{ApiId}/exports/{Specification}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def export_api(api_id: str, specification: str, output_type: str, *, export_version: str | None = None, include_extensions: bool | None = None, stage_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `specification`, `output_type`
- **Params**: `api_id` — path `ApiId` · `specification` — path `Specification` · `output_type` — query `outputType` · `export_version` — query `exportVersion` · `include_extensions` — query `includeExtensions` · `stage_name` — query `stageName`
- **Returns (parsed)**: `ExportApiResponse`
- **Returns (raw)**: `ApiResult[ExportApiResponse, ExportApiErrorBody]`
- **Error**: `ExportApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExportApiResponse` | `aws_api_gateway/models/export_api_response.py` |
| `ExportApiErrorBody` | `aws_api_gateway/errors/export_api_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.operations.get_account

- **Route**: `GET /account`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_account(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Account`
- **Returns (raw)**: `ApiResult[Account, GetAccountErrorBody]`
- **Error**: `GetAccountErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Account` | `aws_api_gateway/models/account.py` |
| `GetAccountErrorBody` | `aws_api_gateway/errors/get_account_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.operations.get_export

- **Route**: `GET /restapis/{restApiId}/stages/{stageName}/exports/{exportType}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_export(rest_api_id: str, stage_name: str, export_type: str, *, accept: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `stage_name`, `export_type`
- **Params**: `rest_api_id` — path `restApiId` · `stage_name` — path `stageName` · `export_type` — path `exportType` · `accept` — header `Accept`
- **Returns (parsed)**: `ExportResponse`
- **Returns (raw)**: `ApiResult[ExportResponse, GetExportErrorBody]`
- **Error**: `GetExportErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExportResponse` | `aws_api_gateway/models/export_response.py` |
| `GetExportErrorBody` | `aws_api_gateway/errors/get_export_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.operations.get_model_template

- **Route**: `GET /restapis/{restApiId}/models/{modelName}/default_template`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_model_template(rest_api_id: str, model_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `model_name`
- **Params**: `rest_api_id` — path `restApiId` · `model_name` — path `modelName`
- **Returns (parsed)**: `Template`
- **Returns (raw)**: `ApiResult[Template, GetModelTemplateErrorBody]`
- **Error**: `GetModelTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Template` | `aws_api_gateway/models/template.py` |
| `GetModelTemplateErrorBody` | `aws_api_gateway/errors/get_model_template_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.operations.get_model_template_amazon_api_gateway_operations_api

- **Route**: `GET /v2/apis/{ApiId}/models/{ModelId}/template`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_model_template_amazon_api_gateway_operations_api(api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `api_id`, `model_id`
- **Params**: `api_id` — path `ApiId` · `model_id` — path `ModelId`
- **Returns (parsed)**: `GetModelTemplateResponse`
- **Returns (raw)**: `ApiResult[GetModelTemplateResponse, GetModelTemplateAmazonApiGatewayOperationsApiErrorBody]`
- **Error**: `GetModelTemplateAmazonApiGatewayOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayNotFoundException` [404] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetModelTemplateResponse` | `aws_api_gateway/models/get_model_template_response.py` |
| `GetModelTemplateAmazonApiGatewayOperationsApiErrorBody` | `aws_api_gateway/errors/get_model_template_amazon_api_gateway_operations_api_error.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.operations.get_sdk

- **Route**: `GET /restapis/{restApiId}/stages/{stageName}/sdks/{sdkType}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_sdk(rest_api_id: str, stage_name: str, sdk_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rest_api_id`, `stage_name`, `sdk_type`
- **Params**: `rest_api_id` — path `restApiId` · `stage_name` — path `stageName` · `sdk_type` — path `sdkType`
- **Returns (parsed)**: `SdkResponse`
- **Returns (raw)**: `ApiResult[SdkResponse, GetSdkErrorBody]`
- **Error**: `GetSdkErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SdkResponse` | `aws_api_gateway/models/sdk_response.py` |
| `GetSdkErrorBody` | `aws_api_gateway/errors/get_sdk_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.operations.get_sdk_type

- **Route**: `GET /sdktypes/{id}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_sdk_type(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `SdkType`
- **Returns (raw)**: `ApiResult[SdkType, GetSdkTypeErrorBody]`
- **Error**: `GetSdkTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SdkType` | `aws_api_gateway/models/sdk_type.py` |
| `GetSdkTypeErrorBody` | `aws_api_gateway/errors/get_sdk_type_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.operations.get_sdk_types

- **Route**: `GET /sdktypes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_sdk_types(*, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `position` — query · `limit` — query
- **Returns (parsed)**: `SdkTypes`
- **Returns (raw)**: `ApiResult[SdkTypes, GetSdkTypesErrorBody]`
- **Error**: `GetSdkTypesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SdkTypes` | `aws_api_gateway/models/sdk_types.py` |
| `GetSdkTypesErrorBody` | `aws_api_gateway/errors/get_sdk_types_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.operations.get_usage

- **Route**: `GET /usageplans/{usagePlanId}/usage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_usage(usage_plan_id: str, start_date: str, end_date: str, *, key_id: str | None = None, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `usage_plan_id`, `start_date`, `end_date`
- **Params**: `usage_plan_id` — path `usagePlanId` · `start_date` — query `startDate` · `end_date` — query `endDate` · `key_id` — query `keyId` · `position` — query · `limit` — query
- **Returns (parsed)**: `Usage`
- **Returns (raw)**: `ApiResult[Usage, GetUsageErrorBody]`
- **Error**: `GetUsageErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Usage` | `aws_api_gateway/models/usage.py` |
| `GetUsageErrorBody` | `aws_api_gateway/errors/get_usage_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.operations.preview_portal

- **Route**: `POST /v2/portals/{PortalId}/preview`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def preview_portal(portal_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_id`
- **Params**: `portal_id` — path `PortalId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PreviewPortalErrorBody]`
- **Error**: `PreviewPortalErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PreviewPortalErrorBody` | `aws_api_gateway/errors/preview_portal_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.operations.publish_portal

- **Route**: `POST /v2/portals/{PortalId}/publish`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def publish_portal(portal_id: str, *, body: V2PortalsPublishRequest | V2PortalsPublishRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `portal_id`
- **Params**: `portal_id` — path `PortalId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PublishPortalErrorBody]`
- **Error**: `PublishPortalErrorBody` — **Case A (typed)**
- **Error arms**: `ApigatewayBadRequestException` [400] · `AccessDeniedException` [403] · `ApigatewayNotFoundException` [404] · `ApigatewayConflictException` [409] · `ApigatewayTooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2PortalsPublishRequest` | `aws_api_gateway/models/v2_portals_publish_request.py` |
| `V2PortalsPublishRequestDict` | `aws_api_gateway/models/v2_portals_publish_request.py` |
| `PublishPortalErrorBody` | `aws_api_gateway/errors/publish_portal_error.py` |
| `ApigatewayBadRequestException` | `aws_api_gateway/models/apigateway_bad_request_exception.py` |
| `AccessDeniedException` | `aws_api_gateway/models/access_denied_exception.py` |
| `ApigatewayNotFoundException` | `aws_api_gateway/models/apigateway_not_found_exception.py` |
| `ApigatewayConflictException` | `aws_api_gateway/models/apigateway_conflict_exception.py` |
| `ApigatewayTooManyRequestsException` | `aws_api_gateway/models/apigateway_too_many_requests_exception.py` |

### client.operations.reject_domain_name_access_association

- **Route**: `POST /rejectdomainnameaccessassociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_domain_name_access_association(domain_name_access_association_arn: str, domain_name_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name_access_association_arn`, `domain_name_arn`
- **Params**: `domain_name_access_association_arn` — query `domainNameAccessAssociationArn` · `domain_name_arn` — query `domainNameArn`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RejectDomainNameAccessAssociationErrorBody]`
- **Error**: `RejectDomainNameAccessAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RejectDomainNameAccessAssociationErrorBody` | `aws_api_gateway/errors/reject_domain_name_access_association_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.operations.update_account

- **Route**: `PATCH /account`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_account(*, body: AccountRequest | AccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Account`
- **Returns (raw)**: `ApiResult[Account, UpdateAccountErrorBody]`
- **Error**: `UpdateAccountErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountRequest` | `aws_api_gateway/models/account_request.py` |
| `AccountRequestDict` | `aws_api_gateway/models/account_request.py` |
| `Account` | `aws_api_gateway/models/account.py` |
| `UpdateAccountErrorBody` | `aws_api_gateway/errors/update_account_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.operations.update_usage

- **Route**: `PATCH /usageplans/{usagePlanId}/keys/{keyId}/usage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_usage(usage_plan_id: str, key_id: str, *, body: UsageplansKeysUsageRequest | UsageplansKeysUsageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `usage_plan_id`, `key_id`
- **Params**: `usage_plan_id` — path `usagePlanId` · `key_id` — path `keyId` · `body` — JSON body
- **Returns (parsed)**: `Usage`
- **Returns (raw)**: `ApiResult[Usage, UpdateUsageErrorBody]`
- **Error**: `UpdateUsageErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageplansKeysUsageRequest` | `aws_api_gateway/models/usageplans_keys_usage_request.py` |
| `UsageplansKeysUsageRequestDict` | `aws_api_gateway/models/usageplans_keys_usage_request.py` |
| `Usage` | `aws_api_gateway/models/usage.py` |
| `UpdateUsageErrorBody` | `aws_api_gateway/errors/update_usage_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

