from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_access_log_settings_error import (
    DeleteAccessLogSettingsErrorBody,
    delete_access_log_settings_error_mapper,
)
from ..errors.delete_cors_configuration_error import (
    DeleteCorsConfigurationErrorBody,
    delete_cors_configuration_error_mapper,
)
from ..errors.delete_route_request_parameter_error import (
    DeleteRouteRequestParameterErrorBody,
    delete_route_request_parameter_error_mapper,
)
from ..errors.delete_route_settings_error import DeleteRouteSettingsErrorBody, delete_route_settings_error_mapper
from ..errors.disable_portal_error import DisablePortalErrorBody, disable_portal_error_mapper
from ..errors.export_api_error import ExportApiErrorBody, export_api_error_mapper
from ..errors.get_account_error import GetAccountErrorBody, get_account_error_mapper
from ..errors.get_export_error import GetExportErrorBody, get_export_error_mapper
from ..errors.get_model_template_amazon_api_gateway_operations_api_error import (
    GetModelTemplateAmazonApiGatewayOperationsApiErrorBody,
    get_model_template_amazon_api_gateway_operations_api_error_mapper,
)
from ..errors.get_model_template_error import GetModelTemplateErrorBody, get_model_template_error_mapper
from ..errors.get_sdk_error import GetSdkErrorBody, get_sdk_error_mapper
from ..errors.get_sdk_type_error import GetSdkTypeErrorBody, get_sdk_type_error_mapper
from ..errors.get_sdk_types_error import GetSdkTypesErrorBody, get_sdk_types_error_mapper
from ..errors.get_usage_error import GetUsageErrorBody, get_usage_error_mapper
from ..errors.preview_portal_error import PreviewPortalErrorBody, preview_portal_error_mapper
from ..errors.publish_portal_error import PublishPortalErrorBody, publish_portal_error_mapper
from ..errors.reject_domain_name_access_association_error import (
    RejectDomainNameAccessAssociationErrorBody,
    reject_domain_name_access_association_error_mapper,
)
from ..errors.update_account_error import UpdateAccountErrorBody, update_account_error_mapper
from ..errors.update_usage_error import UpdateUsageErrorBody, update_usage_error_mapper
from ..models.account import Account
from ..models.account_request import AccountRequest, AccountRequestDict
from ..models.export_api_response import ExportApiResponse
from ..models.export_response import ExportResponse
from ..models.get_model_template_response import GetModelTemplateResponse
from ..models.sdk_response import SdkResponse
from ..models.sdk_type import SdkType
from ..models.sdk_types import SdkTypes
from ..models.template import Template
from ..models.usage import Usage
from ..models.usageplans_keys_usage_request import UsageplansKeysUsageRequest, UsageplansKeysUsageRequestDict
from ..models.v2_portals_publish_request import V2PortalsPublishRequest, V2PortalsPublishRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def delete_access_log_settings(
        self, api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the AccessLogSettings for a Stage. To disable access logging for a Stage, delete its
        AccessLogSettings.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_access_log_settings(api_id, stage_name, request_options=request_options)
        )

    def delete_cors_configuration(self, api_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a CORS configuration.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_cors_configuration(api_id, request_options=request_options))

    def delete_route_request_parameter(
        self,
        api_id: str,
        request_parameter_key: str,
        route_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a route request parameter. Supported only for WebSocket APIs.

        Args:
            api_id: The API identifier.
            request_parameter_key: The route request parameter key.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_route_request_parameter(
                api_id, request_parameter_key, route_id, request_options=request_options
            ),
        )

    def delete_route_settings(
        self, api_id: str, route_key: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the RouteSettings for a stage.

        Args:
            api_id: The API identifier.
            route_key: The route key.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_route_settings(
                api_id, route_key, stage_name, request_options=request_options
            ),
        )

    def disable_portal(self, portal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes the publication of a portal portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException NotFoundException
                TooManyRequestsException ``error`` is ``ApigatewayBadRequestException | AccessDeniedException |
                ApigatewayNotFoundException | ApigatewayConflictException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.disable_portal(portal_id, request_options=request_options))

    def export_api(
        self,
        api_id: str,
        specification: str,
        output_type: str,
        *,
        export_version: str | None = None,
        include_extensions: bool | None = None,
        stage_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ExportApiResponse:
        """Send a ``GET`` request.

        Args:
            api_id: The API identifier.
            specification: The version of the API specification to use. OAS30, for OpenAPI 3.0, is the only supported
                value.
            output_type: The output type of the exported definition file. Valid values are JSON and YAML.
            export_version: The version of the API Gateway export algorithm. API Gateway uses the latest version by
                default. Currently, the only supported version is 1.0.
            include_extensions: Specifies whether to include API Gateway extensions in the exported API definition. API
                Gateway extensions are included by default.
            stage_name: The name of the API stage to export. If you don't specify this property, a representation of the
                latest API configuration is exported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.export_api(
                api_id,
                specification,
                output_type,
                export_version=export_version,
                include_extensions=include_extensions,
                stage_name=stage_name,
                request_options=request_options,
            ),
        )

    def get_account(self, *, request_options: RequestOptionsOrDict | None = None) -> Account:
        """Gets information about the current Account resource.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.get_account(request_options=request_options))

    def get_export(
        self,
        rest_api_id: str,
        stage_name: str,
        export_type: str,
        *,
        accept: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ExportResponse:
        """Exports a deployed version of a RestApi in a specified format.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage that will be exported.
            export_type: The type of export. Acceptable values are 'oas30' for OpenAPI 3.0.x and 'swagger' for
                Swagger/OpenAPI 2.0.
            accept: The content-type of the export, for example application/json. Currently application/json and
                application/yaml are supported for exportType ofoas30 and swagger. This should be specified in the
                Accept header for direct API requests.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.get_export(
                rest_api_id, stage_name, export_type, accept=accept, request_options=request_options
            ),
        )

    def get_model_template(
        self, rest_api_id: str, model_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Template:
        """Generates a sample mapping template that can be used to transform a payload into the structure of a model.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model for which to generate a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_model_template(rest_api_id, model_name, request_options=request_options)
        )

    def get_model_template_amazon_api_gateway_operations_api(
        self, api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetModelTemplateResponse:
        """Gets a model template.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_model_template_amazon_api_gateway_operations_api(
                api_id, model_id, request_options=request_options
            ),
        )

    def get_sdk(
        self, rest_api_id: str, stage_name: str, sdk_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SdkResponse:
        """Generates a client SDK for a RestApi and Stage.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage that the SDK will use.
            sdk_type: The language for the generated SDK. Currently java, javascript, android, objectivec (for iOS),
                swift (for iOS), and ruby are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.get_sdk(rest_api_id, stage_name, sdk_type, request_options=request_options)
        )

    def get_sdk_type(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> SdkType:
        """Gets an SDK type.

        Args:
            id_: The identifier of the queried SdkType instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.get_sdk_type(id_, request_options=request_options))

    def get_sdk_types(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SdkTypes:
        """Gets SDK types

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_sdk_types(position=position, limit=limit, request_options=request_options)
        )

    def get_usage(
        self,
        usage_plan_id: str,
        start_date: str,
        end_date: str,
        *,
        key_id: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Usage:
        """Gets the usage data of a usage plan in a specified time interval.

        Args:
            usage_plan_id: The Id of the usage plan associated with the usage data.
            start_date: The starting date (e.g., 2016-01-01) of the usage data.
            end_date: The ending date (e.g., 2016-12-31) of the usage data.
            key_id: The Id of the API key associated with the resultant usage data.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_usage(
                usage_plan_id,
                start_date,
                end_date,
                key_id=key_id,
                position=position,
                limit=limit,
                request_options=request_options,
            ),
        )

    def preview_portal(self, portal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Creates a portal preview.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException NotFoundException
                TooManyRequestsException ``error`` is ``ApigatewayBadRequestException | AccessDeniedException |
                ApigatewayNotFoundException | ApigatewayConflictException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.preview_portal(portal_id, request_options=request_options))

    def publish_portal(
        self,
        portal_id: str,
        *,
        body: V2PortalsPublishRequest | V2PortalsPublishRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Publishes a portal.

        Args:
            portal_id: The portal identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException NotFoundException
                TooManyRequestsException ``error`` is ``ApigatewayBadRequestException | AccessDeniedException |
                ApigatewayNotFoundException | ApigatewayConflictException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(self._with_raw_response.publish_portal(portal_id, body=body, request_options=request_options))

    def reject_domain_name_access_association(
        self,
        domain_name_access_association_arn: str,
        domain_name_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Rejects a domain name access association with a private custom domain name. To reject a domain name access
        association with an access association source in another AWS account, use this operation. To remove a domain
        name access association with an access association source in your own account, use the
        DeleteDomainNameAccessAssociation operation.

        Args:
            domain_name_access_association_arn: The ARN of the domain name access association resource.
            domain_name_arn: The ARN of the domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.reject_domain_name_access_association(
                domain_name_access_association_arn, domain_name_arn, request_options=request_options
            ),
        )

    def update_account(
        self,
        *,
        body: AccountRequest | AccountRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Account:
        """Changes information about the current Account resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(self._with_raw_response.update_account(body=body, request_options=request_options))

    def update_usage(
        self,
        usage_plan_id: str,
        key_id: str,
        *,
        body: UsageplansKeysUsageRequest | UsageplansKeysUsageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Usage:
        """Grants a temporary extension to the remaining quota of a usage plan associated with a specified API key.

        Args:
            usage_plan_id: The Id of the usage plan associated with the usage data.
            key_id: The identifier of the API key associated with the usage plan in which a temporary extension is
                granted to the remaining quota.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            self._with_raw_response.update_usage(usage_plan_id, key_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def delete_access_log_settings(
        self, api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the AccessLogSettings for a Stage. To disable access logging for a Stage, delete its
        AccessLogSettings.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_access_log_settings(
                api_id, stage_name, request_options=request_options
            ),
        )

    async def delete_cors_configuration(
        self, api_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a CORS configuration.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.delete_cors_configuration(api_id, request_options=request_options))

    async def delete_route_request_parameter(
        self,
        api_id: str,
        request_parameter_key: str,
        route_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a route request parameter. Supported only for WebSocket APIs.

        Args:
            api_id: The API identifier.
            request_parameter_key: The route request parameter key.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_route_request_parameter(
                api_id, request_parameter_key, route_id, request_options=request_options
            ),
        )

    async def delete_route_settings(
        self, api_id: str, route_key: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the RouteSettings for a stage.

        Args:
            api_id: The API identifier.
            route_key: The route key.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_route_settings(
                api_id, route_key, stage_name, request_options=request_options
            ),
        )

    async def disable_portal(self, portal_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes the publication of a portal portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException NotFoundException
                TooManyRequestsException ``error`` is ``ApigatewayBadRequestException | AccessDeniedException |
                ApigatewayNotFoundException | ApigatewayConflictException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(await self._with_raw_response.disable_portal(portal_id, request_options=request_options))

    async def export_api(
        self,
        api_id: str,
        specification: str,
        output_type: str,
        *,
        export_version: str | None = None,
        include_extensions: bool | None = None,
        stage_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ExportApiResponse:
        """Send a ``GET`` request.

        Args:
            api_id: The API identifier.
            specification: The version of the API specification to use. OAS30, for OpenAPI 3.0, is the only supported
                value.
            output_type: The output type of the exported definition file. Valid values are JSON and YAML.
            export_version: The version of the API Gateway export algorithm. API Gateway uses the latest version by
                default. Currently, the only supported version is 1.0.
            include_extensions: Specifies whether to include API Gateway extensions in the exported API definition. API
                Gateway extensions are included by default.
            stage_name: The name of the API stage to export. If you don't specify this property, a representation of the
                latest API configuration is exported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException ``error`` is
                ``ApigatewayBadRequestException | ApigatewayNotFoundException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.export_api(
                api_id,
                specification,
                output_type,
                export_version=export_version,
                include_extensions=include_extensions,
                stage_name=stage_name,
                request_options=request_options,
            ),
        )

    async def get_account(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Account:
        """Gets information about the current Account resource.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_account(request_options=request_options))

    async def get_export(
        self,
        rest_api_id: str,
        stage_name: str,
        export_type: str,
        *,
        accept: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ExportResponse:
        """Exports a deployed version of a RestApi in a specified format.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage that will be exported.
            export_type: The type of export. Acceptable values are 'oas30' for OpenAPI 3.0.x and 'swagger' for
                Swagger/OpenAPI 2.0.
            accept: The content-type of the export, for example application/json. Currently application/json and
                application/yaml are supported for exportType ofoas30 and swagger. This should be specified in the
                Accept header for direct API requests.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_export(
                rest_api_id, stage_name, export_type, accept=accept, request_options=request_options
            ),
        )

    async def get_model_template(
        self, rest_api_id: str, model_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Template:
        """Generates a sample mapping template that can be used to transform a payload into the structure of a model.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model for which to generate a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_model_template(rest_api_id, model_name, request_options=request_options)
        )

    async def get_model_template_amazon_api_gateway_operations_api(
        self, api_id: str, model_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetModelTemplateResponse:
        """Gets a model template.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NotFoundException TooManyRequestsException ``error`` is ``ApigatewayNotFoundException |
                ApigatewayTooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_model_template_amazon_api_gateway_operations_api(
                api_id, model_id, request_options=request_options
            ),
        )

    async def get_sdk(
        self,
        rest_api_id: str,
        stage_name: str,
        sdk_type: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SdkResponse:
        """Generates a client SDK for a RestApi and Stage.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage that the SDK will use.
            sdk_type: The language for the generated SDK. Currently java, javascript, android, objectivec (for iOS),
                swift (for iOS), and ruby are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_sdk(rest_api_id, stage_name, sdk_type, request_options=request_options)
        )

    async def get_sdk_type(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> SdkType:
        """Gets an SDK type.

        Args:
            id_: The identifier of the queried SdkType instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_sdk_type(id_, request_options=request_options))

    async def get_sdk_types(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SdkTypes:
        """Gets SDK types

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_sdk_types(position=position, limit=limit, request_options=request_options)
        )

    async def get_usage(
        self,
        usage_plan_id: str,
        start_date: str,
        end_date: str,
        *,
        key_id: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Usage:
        """Gets the usage data of a usage plan in a specified time interval.

        Args:
            usage_plan_id: The Id of the usage plan associated with the usage data.
            start_date: The starting date (e.g., 2016-01-01) of the usage data.
            end_date: The ending date (e.g., 2016-12-31) of the usage data.
            key_id: The Id of the API key associated with the resultant usage data.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException NotFoundException TooManyRequestsException UnauthorizedException ``error`` is
                ``BadRequestException | UnauthorizedException | NotFoundException | TooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_usage(
                usage_plan_id,
                start_date,
                end_date,
                key_id=key_id,
                position=position,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def preview_portal(
        self, portal_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Creates a portal preview.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException NotFoundException
                TooManyRequestsException ``error`` is ``ApigatewayBadRequestException | AccessDeniedException |
                ApigatewayNotFoundException | ApigatewayConflictException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(await self._with_raw_response.preview_portal(portal_id, request_options=request_options))

    async def publish_portal(
        self,
        portal_id: str,
        *,
        body: V2PortalsPublishRequest | V2PortalsPublishRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Publishes a portal.

        Args:
            portal_id: The portal identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException ConflictException NotFoundException
                TooManyRequestsException ``error`` is ``ApigatewayBadRequestException | AccessDeniedException |
                ApigatewayNotFoundException | ApigatewayConflictException | ApigatewayTooManyRequestsException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.publish_portal(portal_id, body=body, request_options=request_options)
        )

    async def reject_domain_name_access_association(
        self,
        domain_name_access_association_arn: str,
        domain_name_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Rejects a domain name access association with a private custom domain name. To reject a domain name access
        association with an access association source in another AWS account, use this operation. To remove a domain
        name access association with an access association source in your own account, use the
        DeleteDomainNameAccessAssociation operation.

        Args:
            domain_name_access_association_arn: The ARN of the domain name access association resource.
            domain_name_arn: The ARN of the domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException NotFoundException TooManyRequestsException
                UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException | NotFoundException |
                ConflictException | TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.reject_domain_name_access_association(
                domain_name_access_association_arn, domain_name_arn, request_options=request_options
            ),
        )

    async def update_account(
        self,
        *,
        body: AccountRequest | AccountRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Account:
        """Changes information about the current Account resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(await self._with_raw_response.update_account(body=body, request_options=request_options))

    async def update_usage(
        self,
        usage_plan_id: str,
        key_id: str,
        *,
        body: UsageplansKeysUsageRequest | UsageplansKeysUsageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Usage:
        """Grants a temporary extension to the remaining quota of a usage plan associated with a specified API key.

        Args:
            usage_plan_id: The Id of the usage plan associated with the usage data.
            key_id: The identifier of the API key associated with the usage plan in which a temporary extension is
                granted to the remaining quota.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ConflictException LimitExceededException; TooManyRequestsException
                NotFoundException UnauthorizedException ``error`` is ``BadRequestException | UnauthorizedException |
                NotFoundException | ConflictException | LimitExceededException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_usage(
                usage_plan_id, key_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_access_log_settings(
        self, api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteAccessLogSettingsErrorBody]:
        """Deletes the AccessLogSettings for a Stage. To disable access logging for a Stage, delete its
        AccessLogSettings.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}/accesslogsettings"),
            path_params=[param[str]("ApiId", api_id), param[str]("StageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_access_log_settings_error_mapper,
            request_options=request_options,
        )

    def delete_cors_configuration(
        self, api_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteCorsConfigurationErrorBody]:
        """Deletes a CORS configuration.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/cors"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_cors_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_route_request_parameter(
        self,
        api_id: str,
        request_parameter_key: str,
        route_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteRouteRequestParameterErrorBody]:
        """Deletes a route request parameter. Supported only for WebSocket APIs.

        Args:
            api_id: The API identifier.
            request_parameter_key: The route request parameter key.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/apis/{ApiId}/routes/{RouteId}/requestparameters/{RequestParameterKey}"
            ),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("RequestParameterKey", request_parameter_key),
                param[str]("RouteId", route_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_route_request_parameter_error_mapper,
            request_options=request_options,
        )

    def delete_route_settings(
        self, api_id: str, route_key: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRouteSettingsErrorBody]:
        """Deletes the RouteSettings for a stage.

        Args:
            api_id: The API identifier.
            route_key: The route key.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}/routesettings/{RouteKey}"),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("RouteKey", route_key),
                param[str]("StageName", stage_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_route_settings_error_mapper,
            request_options=request_options,
        )

    def disable_portal(
        self, portal_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DisablePortalErrorBody]:
        """Deletes the publication of a portal portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/portals/{PortalId}/publish"),
            path_params=[param[str]("PortalId", portal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=disable_portal_error_mapper,
            request_options=request_options,
        )

    def export_api(
        self,
        api_id: str,
        specification: str,
        output_type: str,
        *,
        export_version: str | None = None,
        include_extensions: bool | None = None,
        stage_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ExportApiResponse, ExportApiErrorBody]:
        """Send a ``GET`` request.

        Args:
            api_id: The API identifier.
            specification: The version of the API specification to use. OAS30, for OpenAPI 3.0, is the only supported
                value.
            output_type: The output type of the exported definition file. Valid values are JSON and YAML.
            export_version: The version of the API Gateway export algorithm. API Gateway uses the latest version by
                default. Currently, the only supported version is 1.0.
            include_extensions: Specifies whether to include API Gateway extensions in the exported API definition. API
                Gateway extensions are included by default.
            stage_name: The name of the API stage to export. If you don't specify this property, a representation of the
                latest API configuration is exported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/exports/{Specification}"),
            path_params=[param[str]("ApiId", api_id), param[str]("Specification", specification)],
            query_params=[
                param[str]("outputType", output_type),
                param[str | None]("exportVersion", export_version),
                param[bool | None]("includeExtensions", include_extensions),
                param[str | None]("stageName", stage_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ExportApiResponse],
            error_mapper=export_api_error_mapper,
            request_options=request_options,
        )

    def get_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Account, GetAccountErrorBody]:
        """Gets information about the current Account resource.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/account"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Account],
            error_mapper=get_account_error_mapper,
            request_options=request_options,
        )

    def get_export(
        self,
        rest_api_id: str,
        stage_name: str,
        export_type: str,
        *,
        accept: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ExportResponse, GetExportErrorBody]:
        """Exports a deployed version of a RestApi in a specified format.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage that will be exported.
            export_type: The type of export. Acceptable values are 'oas30' for OpenAPI 3.0.x and 'swagger' for
                Swagger/OpenAPI 2.0.
            accept: The content-type of the export, for example application/json. Currently application/json and
                application/yaml are supported for exportType ofoas30 and swagger. This should be specified in the
                Accept header for direct API requests.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}/exports/{exportType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("stageName", stage_name),
                param[str]("exportType", export_type),
            ],
            headers=[param[str | None]("Accept", accept)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ExportResponse],
            error_mapper=get_export_error_mapper,
            request_options=request_options,
        )

    def get_model_template(
        self, rest_api_id: str, model_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Template, GetModelTemplateErrorBody]:
        """Generates a sample mapping template that can be used to transform a payload into the structure of a model.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model for which to generate a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/models/{modelName}/default_template"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("modelName", model_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Template],
            error_mapper=get_model_template_error_mapper,
            request_options=request_options,
        )

    def get_model_template_amazon_api_gateway_operations_api(
        self, api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelTemplateResponse, GetModelTemplateAmazonApiGatewayOperationsApiErrorBody]:
        """Gets a model template.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/models/{ModelId}/template"),
            path_params=[param[str]("ApiId", api_id), param[str]("ModelId", model_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetModelTemplateResponse],
            error_mapper=get_model_template_amazon_api_gateway_operations_api_error_mapper,
            request_options=request_options,
        )

    def get_sdk(
        self, rest_api_id: str, stage_name: str, sdk_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SdkResponse, GetSdkErrorBody]:
        """Generates a client SDK for a RestApi and Stage.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage that the SDK will use.
            sdk_type: The language for the generated SDK. Currently java, javascript, android, objectivec (for iOS),
                swift (for iOS), and ruby are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}/sdks/{sdkType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("stageName", stage_name),
                param[str]("sdkType", sdk_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SdkResponse],
            error_mapper=get_sdk_error_mapper,
            request_options=request_options,
        )

    def get_sdk_type(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SdkType, GetSdkTypeErrorBody]:
        """Gets an SDK type.

        Args:
            id_: The identifier of the queried SdkType instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sdktypes/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SdkType],
            error_mapper=get_sdk_type_error_mapper,
            request_options=request_options,
        )

    def get_sdk_types(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SdkTypes, GetSdkTypesErrorBody]:
        """Gets SDK types

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sdktypes"),
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SdkTypes],
            error_mapper=get_sdk_types_error_mapper,
            request_options=request_options,
        )

    def get_usage(
        self,
        usage_plan_id: str,
        start_date: str,
        end_date: str,
        *,
        key_id: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Usage, GetUsageErrorBody]:
        """Gets the usage data of a usage plan in a specified time interval.

        Args:
            usage_plan_id: The Id of the usage plan associated with the usage data.
            start_date: The starting date (e.g., 2016-01-01) of the usage data.
            end_date: The ending date (e.g., 2016-12-31) of the usage data.
            key_id: The Id of the API key associated with the resultant usage data.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usageplans/{usagePlanId}/usage"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            query_params=[
                param[str]("startDate", start_date),
                param[str]("endDate", end_date),
                param[str | None]("keyId", key_id),
                param[str | None]("position", position),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Usage],
            error_mapper=get_usage_error_mapper,
            request_options=request_options,
        )

    def preview_portal(
        self, portal_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], PreviewPortalErrorBody]:
        """Creates a portal preview.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portals/{PortalId}/preview"),
            path_params=[param[str]("PortalId", portal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=preview_portal_error_mapper,
            request_options=request_options,
        )

    def publish_portal(
        self,
        portal_id: str,
        *,
        body: V2PortalsPublishRequest | V2PortalsPublishRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PublishPortalErrorBody]:
        """Publishes a portal.

        Args:
            portal_id: The portal identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portals/{PortalId}/publish"),
            path_params=[param[str]("PortalId", portal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalsPublishRequest | V2PortalsPublishRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=publish_portal_error_mapper,
            request_options=request_options,
        )

    def reject_domain_name_access_association(
        self,
        domain_name_access_association_arn: str,
        domain_name_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RejectDomainNameAccessAssociationErrorBody]:
        """Rejects a domain name access association with a private custom domain name. To reject a domain name access
        association with an access association source in another AWS account, use this operation. To remove a domain
        name access association with an access association source in your own account, use the
        DeleteDomainNameAccessAssociation operation.

        Args:
            domain_name_access_association_arn: The ARN of the domain name access association resource.
            domain_name_arn: The ARN of the domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/rejectdomainnameaccessassociations"),
            query_params=[
                param[str]("domainNameAccessAssociationArn", domain_name_access_association_arn),
                param[str]("domainNameArn", domain_name_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=reject_domain_name_access_association_error_mapper,
            request_options=request_options,
        )

    def update_account(
        self,
        *,
        body: AccountRequest | AccountRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Account, UpdateAccountErrorBody]:
        """Changes information about the current Account resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/account"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountRequest | AccountRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Account],
            error_mapper=update_account_error_mapper,
            request_options=request_options,
        )

    def update_usage(
        self,
        usage_plan_id: str,
        key_id: str,
        *,
        body: UsageplansKeysUsageRequest | UsageplansKeysUsageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Usage, UpdateUsageErrorBody]:
        """Grants a temporary extension to the remaining quota of a usage plan associated with a specified API key.

        Args:
            usage_plan_id: The Id of the usage plan associated with the usage data.
            key_id: The identifier of the API key associated with the usage plan in which a temporary extension is
                granted to the remaining quota.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/usageplans/{usagePlanId}/keys/{keyId}/usage"),
            path_params=[param[str]("usagePlanId", usage_plan_id), param[str]("keyId", key_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageplansKeysUsageRequest | UsageplansKeysUsageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[Usage],
            error_mapper=update_usage_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_access_log_settings(
        self, api_id: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteAccessLogSettingsErrorBody]:
        """Deletes the AccessLogSettings for a Stage. To disable access logging for a Stage, delete its
        AccessLogSettings.

        Args:
            api_id: The API identifier.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}/accesslogsettings"),
            path_params=[param[str]("ApiId", api_id), param[str]("StageName", stage_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_access_log_settings_error_mapper,
            request_options=request_options,
        )

    async def delete_cors_configuration(
        self, api_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteCorsConfigurationErrorBody]:
        """Deletes a CORS configuration.

        Args:
            api_id: The API identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/cors"),
            path_params=[param[str]("ApiId", api_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_cors_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_route_request_parameter(
        self,
        api_id: str,
        request_parameter_key: str,
        route_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteRouteRequestParameterErrorBody]:
        """Deletes a route request parameter. Supported only for WebSocket APIs.

        Args:
            api_id: The API identifier.
            request_parameter_key: The route request parameter key.
            route_id: The route ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/v2/apis/{ApiId}/routes/{RouteId}/requestparameters/{RequestParameterKey}"
            ),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("RequestParameterKey", request_parameter_key),
                param[str]("RouteId", route_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_route_request_parameter_error_mapper,
            request_options=request_options,
        )

    async def delete_route_settings(
        self, api_id: str, route_key: str, stage_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRouteSettingsErrorBody]:
        """Deletes the RouteSettings for a stage.

        Args:
            api_id: The API identifier.
            route_key: The route key.
            stage_name: The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores.
                Maximum length is 128 characters.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/apis/{ApiId}/stages/{StageName}/routesettings/{RouteKey}"),
            path_params=[
                param[str]("ApiId", api_id),
                param[str]("RouteKey", route_key),
                param[str]("StageName", stage_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_route_settings_error_mapper,
            request_options=request_options,
        )

    async def disable_portal(
        self, portal_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DisablePortalErrorBody]:
        """Deletes the publication of a portal portal.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/portals/{PortalId}/publish"),
            path_params=[param[str]("PortalId", portal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=disable_portal_error_mapper,
            request_options=request_options,
        )

    async def export_api(
        self,
        api_id: str,
        specification: str,
        output_type: str,
        *,
        export_version: str | None = None,
        include_extensions: bool | None = None,
        stage_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ExportApiResponse, ExportApiErrorBody]:
        """Send a ``GET`` request.

        Args:
            api_id: The API identifier.
            specification: The version of the API specification to use. OAS30, for OpenAPI 3.0, is the only supported
                value.
            output_type: The output type of the exported definition file. Valid values are JSON and YAML.
            export_version: The version of the API Gateway export algorithm. API Gateway uses the latest version by
                default. Currently, the only supported version is 1.0.
            include_extensions: Specifies whether to include API Gateway extensions in the exported API definition. API
                Gateway extensions are included by default.
            stage_name: The name of the API stage to export. If you don't specify this property, a representation of the
                latest API configuration is exported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/exports/{Specification}"),
            path_params=[param[str]("ApiId", api_id), param[str]("Specification", specification)],
            query_params=[
                param[str]("outputType", output_type),
                param[str | None]("exportVersion", export_version),
                param[bool | None]("includeExtensions", include_extensions),
                param[str | None]("stageName", stage_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ExportApiResponse],
            error_mapper=export_api_error_mapper,
            request_options=request_options,
        )

    async def get_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Account, GetAccountErrorBody]:
        """Gets information about the current Account resource.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/account"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Account],
            error_mapper=get_account_error_mapper,
            request_options=request_options,
        )

    async def get_export(
        self,
        rest_api_id: str,
        stage_name: str,
        export_type: str,
        *,
        accept: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ExportResponse, GetExportErrorBody]:
        """Exports a deployed version of a RestApi in a specified format.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage that will be exported.
            export_type: The type of export. Acceptable values are 'oas30' for OpenAPI 3.0.x and 'swagger' for
                Swagger/OpenAPI 2.0.
            accept: The content-type of the export, for example application/json. Currently application/json and
                application/yaml are supported for exportType ofoas30 and swagger. This should be specified in the
                Accept header for direct API requests.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}/exports/{exportType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("stageName", stage_name),
                param[str]("exportType", export_type),
            ],
            headers=[param[str | None]("Accept", accept)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ExportResponse],
            error_mapper=get_export_error_mapper,
            request_options=request_options,
        )

    async def get_model_template(
        self, rest_api_id: str, model_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Template, GetModelTemplateErrorBody]:
        """Generates a sample mapping template that can be used to transform a payload into the structure of a model.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            model_name: The name of the model for which to generate a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/models/{modelName}/default_template"),
            path_params=[param[str]("restApiId", rest_api_id), param[str]("modelName", model_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Template],
            error_mapper=get_model_template_error_mapper,
            request_options=request_options,
        )

    async def get_model_template_amazon_api_gateway_operations_api(
        self, api_id: str, model_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelTemplateResponse, GetModelTemplateAmazonApiGatewayOperationsApiErrorBody]:
        """Gets a model template.

        Args:
            api_id: The API identifier.
            model_id: The model ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/apis/{ApiId}/models/{ModelId}/template"),
            path_params=[param[str]("ApiId", api_id), param[str]("ModelId", model_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetModelTemplateResponse],
            error_mapper=get_model_template_amazon_api_gateway_operations_api_error_mapper,
            request_options=request_options,
        )

    async def get_sdk(
        self,
        rest_api_id: str,
        stage_name: str,
        sdk_type: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SdkResponse, GetSdkErrorBody]:
        """Generates a client SDK for a RestApi and Stage.

        Args:
            rest_api_id: The string identifier of the associated RestApi.
            stage_name: The name of the Stage that the SDK will use.
            sdk_type: The language for the generated SDK. Currently java, javascript, android, objectivec (for iOS),
                swift (for iOS), and ruby are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/restapis/{restApiId}/stages/{stageName}/sdks/{sdkType}"),
            path_params=[
                param[str]("restApiId", rest_api_id),
                param[str]("stageName", stage_name),
                param[str]("sdkType", sdk_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SdkResponse],
            error_mapper=get_sdk_error_mapper,
            request_options=request_options,
        )

    async def get_sdk_type(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SdkType, GetSdkTypeErrorBody]:
        """Gets an SDK type.

        Args:
            id_: The identifier of the queried SdkType instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sdktypes/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SdkType],
            error_mapper=get_sdk_type_error_mapper,
            request_options=request_options,
        )

    async def get_sdk_types(
        self,
        *,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SdkTypes, GetSdkTypesErrorBody]:
        """Gets SDK types

        Args:
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sdktypes"),
            query_params=[param[str | None]("position", position), param[int | None]("limit", limit)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SdkTypes],
            error_mapper=get_sdk_types_error_mapper,
            request_options=request_options,
        )

    async def get_usage(
        self,
        usage_plan_id: str,
        start_date: str,
        end_date: str,
        *,
        key_id: str | None = None,
        position: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Usage, GetUsageErrorBody]:
        """Gets the usage data of a usage plan in a specified time interval.

        Args:
            usage_plan_id: The Id of the usage plan associated with the usage data.
            start_date: The starting date (e.g., 2016-01-01) of the usage data.
            end_date: The ending date (e.g., 2016-12-31) of the usage data.
            key_id: The Id of the API key associated with the resultant usage data.
            position: The current pagination position in the paged result set.
            limit: The maximum number of returned results per page. The default value is 25 and the maximum value is
                500.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/usageplans/{usagePlanId}/usage"),
            path_params=[param[str]("usagePlanId", usage_plan_id)],
            query_params=[
                param[str]("startDate", start_date),
                param[str]("endDate", end_date),
                param[str | None]("keyId", key_id),
                param[str | None]("position", position),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Usage],
            error_mapper=get_usage_error_mapper,
            request_options=request_options,
        )

    async def preview_portal(
        self, portal_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], PreviewPortalErrorBody]:
        """Creates a portal preview.

        Args:
            portal_id: The portal identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portals/{PortalId}/preview"),
            path_params=[param[str]("PortalId", portal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=preview_portal_error_mapper,
            request_options=request_options,
        )

    async def publish_portal(
        self,
        portal_id: str,
        *,
        body: V2PortalsPublishRequest | V2PortalsPublishRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PublishPortalErrorBody]:
        """Publishes a portal.

        Args:
            portal_id: The portal identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/portals/{PortalId}/publish"),
            path_params=[param[str]("PortalId", portal_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2PortalsPublishRequest | V2PortalsPublishRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=publish_portal_error_mapper,
            request_options=request_options,
        )

    async def reject_domain_name_access_association(
        self,
        domain_name_access_association_arn: str,
        domain_name_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RejectDomainNameAccessAssociationErrorBody]:
        """Rejects a domain name access association with a private custom domain name. To reject a domain name access
        association with an access association source in another AWS account, use this operation. To remove a domain
        name access association with an access association source in your own account, use the
        DeleteDomainNameAccessAssociation operation.

        Args:
            domain_name_access_association_arn: The ARN of the domain name access association resource.
            domain_name_arn: The ARN of the domain name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/rejectdomainnameaccessassociations"),
            query_params=[
                param[str]("domainNameAccessAssociationArn", domain_name_access_association_arn),
                param[str]("domainNameArn", domain_name_arn),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=reject_domain_name_access_association_error_mapper,
            request_options=request_options,
        )

    async def update_account(
        self,
        *,
        body: AccountRequest | AccountRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Account, UpdateAccountErrorBody]:
        """Changes information about the current Account resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/account"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountRequest | AccountRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Account],
            error_mapper=update_account_error_mapper,
            request_options=request_options,
        )

    async def update_usage(
        self,
        usage_plan_id: str,
        key_id: str,
        *,
        body: UsageplansKeysUsageRequest | UsageplansKeysUsageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Usage, UpdateUsageErrorBody]:
        """Grants a temporary extension to the remaining quota of a usage plan associated with a specified API key.

        Args:
            usage_plan_id: The Id of the usage plan associated with the usage data.
            key_id: The identifier of the API key associated with the usage plan in which a temporary extension is
                granted to the remaining quota.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/usageplans/{usagePlanId}/keys/{keyId}/usage"),
            path_params=[param[str]("usagePlanId", usage_plan_id), param[str]("keyId", key_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageplansKeysUsageRequest | UsageplansKeysUsageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[Usage],
            error_mapper=update_usage_error_mapper,
            request_options=request_options,
        )
