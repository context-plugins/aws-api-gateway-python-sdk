from . import enums
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .access_denied_exception_error import AccessDeniedExceptionError, AccessDeniedExceptionErrorDict
from .access_log_settings import AccessLogSettings, AccessLogSettingsDict
from .account import Account, AccountDict
from .account_request import AccountRequest, AccountRequestDict
from .acm_managed import AcmManaged, AcmManagedDict
from .api import Api, ApiDict
from .api_key import ApiKey, ApiKeyDict
from .api_key_ids import ApiKeyIds, ApiKeyIdsDict
from .api_keys import ApiKeys, ApiKeysDict
from .api_mapping import ApiMapping, ApiMappingDict
from .api_stage import ApiStage, ApiStageDict
from .apigateway_access_log_settings import ApigatewayAccessLogSettings, ApigatewayAccessLogSettingsDict
from .apigateway_authorizer import ApigatewayAuthorizer, ApigatewayAuthorizerDict
from .apigateway_bad_request_exception import ApigatewayBadRequestException, ApigatewayBadRequestExceptionDict
from .apigateway_bad_request_exception_error import (
    ApigatewayBadRequestExceptionError,
    ApigatewayBadRequestExceptionErrorDict,
)
from .apigateway_conflict_exception import ApigatewayConflictException, ApigatewayConflictExceptionDict
from .apigateway_conflict_exception_error import ApigatewayConflictExceptionError, ApigatewayConflictExceptionErrorDict
from .apigateway_deployment import ApigatewayDeployment, ApigatewayDeploymentDict
from .apigateway_domain_name import ApigatewayDomainName, ApigatewayDomainNameDict
from .apigateway_integration import ApigatewayIntegration, ApigatewayIntegrationDict
from .apigateway_integration_response import ApigatewayIntegrationResponse, ApigatewayIntegrationResponseDict
from .apigateway_model import ApigatewayModel, ApigatewayModelDict
from .apigateway_mutual_tls_authentication import (
    ApigatewayMutualTlsAuthentication,
    ApigatewayMutualTlsAuthenticationDict,
)
from .apigateway_mutual_tls_authentication_input import (
    ApigatewayMutualTlsAuthenticationInput,
    ApigatewayMutualTlsAuthenticationInputDict,
)
from .apigateway_not_found_exception import ApigatewayNotFoundException, ApigatewayNotFoundExceptionDict
from .apigateway_not_found_exception_error import ApigatewayNotFoundExceptionError, ApigatewayNotFoundExceptionErrorDict
from .apigateway_stage import ApigatewayStage, ApigatewayStageDict
from .apigateway_tls_config import ApigatewayTlsConfig, ApigatewayTlsConfigDict
from .apigateway_too_many_requests_exception import (
    ApigatewayTooManyRequestsException,
    ApigatewayTooManyRequestsExceptionDict,
)
from .apigateway_too_many_requests_exception_error import (
    ApigatewayTooManyRequestsExceptionError,
    ApigatewayTooManyRequestsExceptionErrorDict,
)
from .apigateway_vpc_link import ApigatewayVpcLink, ApigatewayVpcLinkDict
from .apikeys_request import ApikeysRequest, ApikeysRequestDict
from .apikeys_request_update_api_key import ApikeysRequestUpdateApiKey, ApikeysRequestUpdateApiKeyDict
from .authorization import Authorization, AuthorizationDict
from .authorizer import Authorizer, AuthorizerDict
from .authorizers import Authorizers, AuthorizersDict
from .bad_request_exception import BadRequestException, BadRequestExceptionDict
from .bad_request_exception_error import BadRequestExceptionError, BadRequestExceptionErrorDict
from .base_path_mapping import BasePathMapping, BasePathMappingDict
from .base_path_mappings import BasePathMappings, BasePathMappingsDict
from .canary_settings import CanarySettings, CanarySettingsDict
from .client_certificate import ClientCertificate, ClientCertificateDict
from .client_certificates import ClientCertificates, ClientCertificatesDict
from .clientcertificates_request import ClientcertificatesRequest, ClientcertificatesRequestDict
from .clientcertificates_request_generate_client_certificate import (
    ClientcertificatesRequestGenerateClientCertificate,
    ClientcertificatesRequestGenerateClientCertificateDict,
)
from .cognito_config import CognitoConfig, CognitoConfigDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .conflict_exception_error import ConflictExceptionError, ConflictExceptionErrorDict
from .cors import Cors, CorsDict
from .create_api_mapping_response import CreateApiMappingResponse, CreateApiMappingResponseDict
from .create_api_response import CreateApiResponse, CreateApiResponseDict
from .create_authorizer_response import CreateAuthorizerResponse, CreateAuthorizerResponseDict
from .create_deployment_response import CreateDeploymentResponse, CreateDeploymentResponseDict
from .create_domain_name_response import CreateDomainNameResponse, CreateDomainNameResponseDict
from .create_integration_response_response import (
    CreateIntegrationResponseResponse,
    CreateIntegrationResponseResponseDict,
)
from .create_integration_result import CreateIntegrationResult, CreateIntegrationResultDict
from .create_model_response import CreateModelResponse, CreateModelResponseDict
from .create_portal_product_response import CreatePortalProductResponse, CreatePortalProductResponseDict
from .create_portal_response import CreatePortalResponse, CreatePortalResponseDict
from .create_product_page_response import CreateProductPageResponse, CreateProductPageResponseDict
from .create_product_rest_endpoint_page_response import (
    CreateProductRestEndpointPageResponse,
    CreateProductRestEndpointPageResponseDict,
)
from .create_route_response_response import CreateRouteResponseResponse, CreateRouteResponseResponseDict
from .create_route_result import CreateRouteResult, CreateRouteResultDict
from .create_routing_rule_response import CreateRoutingRuleResponse, CreateRoutingRuleResponseDict
from .create_stage_response import CreateStageResponse, CreateStageResponseDict
from .create_vpc_link_response import CreateVpcLinkResponse, CreateVpcLinkResponseDict
from .custom_colors import CustomColors, CustomColorsDict
from .deployment import Deployment, DeploymentDict
from .deployment_canary_settings import DeploymentCanarySettings, DeploymentCanarySettingsDict
from .deployments import Deployments, DeploymentsDict
from .display_content import DisplayContent, DisplayContentDict
from .display_content_overrides import DisplayContentOverrides, DisplayContentOverridesDict
from .display_order import DisplayOrder, DisplayOrderDict
from .documentation_part import DocumentationPart, DocumentationPartDict
from .documentation_part_ids import DocumentationPartIds, DocumentationPartIdsDict
from .documentation_part_location import DocumentationPartLocation, DocumentationPartLocationDict
from .documentation_parts import DocumentationParts, DocumentationPartsDict
from .documentation_version import DocumentationVersion, DocumentationVersionDict
from .documentation_versions import DocumentationVersions, DocumentationVersionsDict
from .domain_name import DomainName, DomainNameDict
from .domain_name_access_association import DomainNameAccessAssociation, DomainNameAccessAssociationDict
from .domain_name_access_associations import DomainNameAccessAssociations, DomainNameAccessAssociationsDict
from .domain_name_configuration import DomainNameConfiguration, DomainNameConfigurationDict
from .domain_names import DomainNames, DomainNamesDict
from .domainnameaccessassociations_request import (
    DomainnameaccessassociationsRequest,
    DomainnameaccessassociationsRequestDict,
)
from .domainnames_basepathmappings_request import (
    DomainnamesBasepathmappingsRequest,
    DomainnamesBasepathmappingsRequestDict,
)
from .domainnames_basepathmappings_request_update_base_path_mapping import (
    DomainnamesBasepathmappingsRequestUpdateBasePathMapping,
    DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict,
)
from .domainnames_request import DomainnamesRequest, DomainnamesRequestDict
from .domainnames_request_update_domain_name import (
    DomainnamesRequestUpdateDomainName,
    DomainnamesRequestUpdateDomainNameDict,
)
from .endpoint_configuration import EndpointConfiguration, EndpointConfigurationDict
from .endpoint_configuration_request import EndpointConfigurationRequest, EndpointConfigurationRequestDict
from .endpoint_configuration_response import EndpointConfigurationResponse, EndpointConfigurationResponseDict
from .endpoint_display_content import EndpointDisplayContent, EndpointDisplayContentDict
from .endpoint_display_content_response import EndpointDisplayContentResponse, EndpointDisplayContentResponseDict
from .export_api_response import ExportApiResponse, ExportApiResponseDict
from .export_response import ExportResponse, ExportResponseDict
from .gateway_response import GatewayResponse, GatewayResponseDict
from .gateway_responses import GatewayResponses, GatewayResponsesDict
from .get_api_mapping_response import GetApiMappingResponse, GetApiMappingResponseDict
from .get_api_mappings_response import GetApiMappingsResponse, GetApiMappingsResponseDict
from .get_api_response import GetApiResponse, GetApiResponseDict
from .get_apis_response import GetApisResponse, GetApisResponseDict
from .get_authorizer_response import GetAuthorizerResponse, GetAuthorizerResponseDict
from .get_authorizers_response import GetAuthorizersResponse, GetAuthorizersResponseDict
from .get_connection_response import GetConnectionResponse, GetConnectionResponseDict
from .get_deployment_response import GetDeploymentResponse, GetDeploymentResponseDict
from .get_deployments_response import GetDeploymentsResponse, GetDeploymentsResponseDict
from .get_domain_name_response import GetDomainNameResponse, GetDomainNameResponseDict
from .get_domain_names_response import GetDomainNamesResponse, GetDomainNamesResponseDict
from .get_integration_response_response import GetIntegrationResponseResponse, GetIntegrationResponseResponseDict
from .get_integration_responses_response import GetIntegrationResponsesResponse, GetIntegrationResponsesResponseDict
from .get_integration_result import GetIntegrationResult, GetIntegrationResultDict
from .get_integrations_response import GetIntegrationsResponse, GetIntegrationsResponseDict
from .get_model_response import GetModelResponse, GetModelResponseDict
from .get_model_template_response import GetModelTemplateResponse, GetModelTemplateResponseDict
from .get_models_response import GetModelsResponse, GetModelsResponseDict
from .get_portal_product_response import GetPortalProductResponse, GetPortalProductResponseDict
from .get_portal_product_sharing_policy_response import (
    GetPortalProductSharingPolicyResponse,
    GetPortalProductSharingPolicyResponseDict,
)
from .get_portal_response import GetPortalResponse, GetPortalResponseDict
from .get_product_page_response import GetProductPageResponse, GetProductPageResponseDict
from .get_product_rest_endpoint_page_response import (
    GetProductRestEndpointPageResponse,
    GetProductRestEndpointPageResponseDict,
)
from .get_route_response_response import GetRouteResponseResponse, GetRouteResponseResponseDict
from .get_route_responses_response import GetRouteResponsesResponse, GetRouteResponsesResponseDict
from .get_route_result import GetRouteResult, GetRouteResultDict
from .get_routes_response import GetRoutesResponse, GetRoutesResponseDict
from .get_routing_rule_response import GetRoutingRuleResponse, GetRoutingRuleResponseDict
from .get_stage_response import GetStageResponse, GetStageResponseDict
from .get_stages_response import GetStagesResponse, GetStagesResponseDict
from .get_tags_response import GetTagsResponse, GetTagsResponseDict
from .get_vpc_link_response import GetVpcLinkResponse, GetVpcLinkResponseDict
from .get_vpc_links_response import GetVpcLinksResponse, GetVpcLinksResponseDict
from .identifier_parts import IdentifierParts, IdentifierPartsDict
from .identity import Identity, IdentityDict
from .import_api_response import ImportApiResponse, ImportApiResponseDict
from .integration import Integration, IntegrationDict
from .integration_amazon_api_gateway_methods_api import (
    IntegrationAmazonApiGatewayMethodsApi,
    IntegrationAmazonApiGatewayMethodsApiDict,
)
from .integration_response import IntegrationResponse, IntegrationResponseDict
from .integration_response_amazon_api_gateway_methods_api import (
    IntegrationResponseAmazonApiGatewayMethodsApi,
    IntegrationResponseAmazonApiGatewayMethodsApiDict,
)
from .jwt_configuration import JwtConfiguration, JwtConfigurationDict
from .limit_exceeded_exception import LimitExceededException, LimitExceededExceptionDict
from .limit_exceeded_exception_error import LimitExceededExceptionError, LimitExceededExceptionErrorDict
from .list_portal_products_response import ListPortalProductsResponse, ListPortalProductsResponseDict
from .list_portals_response import ListPortalsResponse, ListPortalsResponseDict
from .list_product_pages_response import ListProductPagesResponse, ListProductPagesResponseDict
from .list_product_rest_endpoint_pages_response import (
    ListProductRestEndpointPagesResponse,
    ListProductRestEndpointPagesResponseDict,
)
from .list_routing_rules_response import ListRoutingRulesResponse, ListRoutingRulesResponseDict
from .method import Method, MethodDict
from .method_response import MethodResponse, MethodResponseDict
from .method_setting import MethodSetting, MethodSettingDict
from .method_snapshot import MethodSnapshot, MethodSnapshotDict
from .model import Model, ModelDict
from .models_model import ModelsModel, ModelsModelDict
from .mutual_tls_authentication import MutualTlsAuthentication, MutualTlsAuthenticationDict
from .mutual_tls_authentication_input import MutualTlsAuthenticationInput, MutualTlsAuthenticationInputDict
from .not_found_exception import NotFoundException, NotFoundExceptionDict
from .not_found_exception_error import NotFoundExceptionError, NotFoundExceptionErrorDict
from .parameter_constraints import ParameterConstraints, ParameterConstraintsDict
from .patch_operation import PatchOperation, PatchOperationDict
from .payload_too_large_exception import PayloadTooLargeException, PayloadTooLargeExceptionDict
from .payload_too_large_exception_error import PayloadTooLargeExceptionError, PayloadTooLargeExceptionErrorDict
from .portal_content import PortalContent, PortalContentDict
from .portal_product_summary import PortalProductSummary, PortalProductSummaryDict
from .portal_summary import PortalSummary, PortalSummaryDict
from .portal_theme import PortalTheme, PortalThemeDict
from .preview import Preview, PreviewDict
from .product_page_summary_no_body import ProductPageSummaryNoBody, ProductPageSummaryNoBodyDict
from .product_rest_endpoint_page_summary_no_body import (
    ProductRestEndpointPageSummaryNoBody,
    ProductRestEndpointPageSummaryNoBodyDict,
)
from .put_routing_rule_response import PutRoutingRuleResponse, PutRoutingRuleResponseDict
from .quota_settings import QuotaSettings, QuotaSettingsDict
from .reimport_api_response import ReimportApiResponse, ReimportApiResponseDict
from .request_validator import RequestValidator, RequestValidatorDict
from .request_validators import RequestValidators, RequestValidatorsDict
from .resource import Resource, ResourceDict
from .resources import Resources, ResourcesDict
from .rest_api import RestApi, RestApiDict
from .rest_apis import RestApis, RestApisDict
from .rest_endpoint_identifier import RestEndpointIdentifier, RestEndpointIdentifierDict
from .restapis_authorizers_request import RestapisAuthorizersRequest, RestapisAuthorizersRequestDict
from .restapis_authorizers_request_test_invoke_authorizer import (
    RestapisAuthorizersRequestTestInvokeAuthorizer,
    RestapisAuthorizersRequestTestInvokeAuthorizerDict,
)
from .restapis_authorizers_request_update_authorizer import (
    RestapisAuthorizersRequestUpdateAuthorizer,
    RestapisAuthorizersRequestUpdateAuthorizerDict,
)
from .restapis_deployments_request import RestapisDeploymentsRequest, RestapisDeploymentsRequestDict
from .restapis_deployments_request_update_deployment import (
    RestapisDeploymentsRequestUpdateDeployment,
    RestapisDeploymentsRequestUpdateDeploymentDict,
)
from .restapis_documentation_parts_request import (
    RestapisDocumentationPartsRequest,
    RestapisDocumentationPartsRequestDict,
)
from .restapis_documentation_parts_request_update_documentation_part import (
    RestapisDocumentationPartsRequestUpdateDocumentationPart,
    RestapisDocumentationPartsRequestUpdateDocumentationPartDict,
)
from .restapis_documentation_versions_request import (
    RestapisDocumentationVersionsRequest,
    RestapisDocumentationVersionsRequestDict,
)
from .restapis_documentation_versions_request_update_documentation_version import (
    RestapisDocumentationVersionsRequestUpdateDocumentationVersion,
    RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict,
)
from .restapis_gatewayresponses_request import RestapisGatewayresponsesRequest, RestapisGatewayresponsesRequestDict
from .restapis_gatewayresponses_request_update_gateway_response import (
    RestapisGatewayresponsesRequestUpdateGatewayResponse,
    RestapisGatewayresponsesRequestUpdateGatewayResponseDict,
)
from .restapis_models_request import RestapisModelsRequest, RestapisModelsRequestDict
from .restapis_models_request_update_model import RestapisModelsRequestUpdateModel, RestapisModelsRequestUpdateModelDict
from .restapis_request import RestapisRequest, RestapisRequestDict
from .restapis_request_update_rest_api import RestapisRequestUpdateRestApi, RestapisRequestUpdateRestApiDict
from .restapis_requestvalidators_request import RestapisRequestvalidatorsRequest, RestapisRequestvalidatorsRequestDict
from .restapis_requestvalidators_request_update_request_validator import (
    RestapisRequestvalidatorsRequestUpdateRequestValidator,
    RestapisRequestvalidatorsRequestUpdateRequestValidatorDict,
)
from .restapis_resources_methods_http_method_integration_request import (
    RestapisResourcesMethodsHttpMethodIntegrationRequest,
    RestapisResourcesMethodsHttpMethodIntegrationRequestDict,
)
from .restapis_resources_methods_http_method_integration_request_update_integration import (
    RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration,
    RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict,
)
from .restapis_resources_methods_http_method_integration_responses_status_code_request import (
    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest,
    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict,
)
from .restapis_resources_methods_http_method_integration_responses_status_code_request_variant_sxpihd import (
    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd,
    RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict,
)
from .restapis_resources_methods_http_method_request import (
    RestapisResourcesMethodsHttpMethodRequest,
    RestapisResourcesMethodsHttpMethodRequestDict,
)
from .restapis_resources_methods_http_method_request_test_invoke_method import (
    RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod,
    RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict,
)
from .restapis_resources_methods_http_method_request_update_method import (
    RestapisResourcesMethodsHttpMethodRequestUpdateMethod,
    RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict,
)
from .restapis_resources_methods_http_method_responses_status_code_request import (
    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest,
    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict,
)
from .restapis_resources_methods_http_method_responses_status_code_request_update_method_response import (
    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse,
    RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict,
)
from .restapis_resources_request import RestapisResourcesRequest, RestapisResourcesRequestDict
from .restapis_resources_request_update_resource import (
    RestapisResourcesRequestUpdateResource,
    RestapisResourcesRequestUpdateResourceDict,
)
from .restapis_stages_request import RestapisStagesRequest, RestapisStagesRequestDict
from .restapis_stages_request_update_stage import RestapisStagesRequestUpdateStage, RestapisStagesRequestUpdateStageDict
from .route import Route, RouteDict
from .route_response import RouteResponse, RouteResponseDict
from .route_settings import RouteSettings, RouteSettingsDict
from .routing_rule import RoutingRule, RoutingRuleDict
from .routing_rule_action import RoutingRuleAction, RoutingRuleActionDict
from .routing_rule_action_invoke_api import RoutingRuleActionInvokeApi, RoutingRuleActionInvokeApiDict
from .routing_rule_condition import RoutingRuleCondition, RoutingRuleConditionDict
from .routing_rule_match_base_paths import RoutingRuleMatchBasePaths, RoutingRuleMatchBasePathsDict
from .routing_rule_match_header_value import RoutingRuleMatchHeaderValue, RoutingRuleMatchHeaderValueDict
from .routing_rule_match_headers import RoutingRuleMatchHeaders, RoutingRuleMatchHeadersDict
from .sdk_configuration_property import SdkConfigurationProperty, SdkConfigurationPropertyDict
from .sdk_response import SdkResponse, SdkResponseDict
from .sdk_type import SdkType, SdkTypeDict
from .sdk_types import SdkTypes, SdkTypesDict
from .section import Section, SectionDict
from .service_unavailable_exception import ServiceUnavailableException, ServiceUnavailableExceptionDict
from .service_unavailable_exception_error import ServiceUnavailableExceptionError, ServiceUnavailableExceptionErrorDict
from .stage import Stage, StageDict
from .stage_key import StageKey, StageKeyDict
from .stages import Stages, StagesDict
from .status_exception import StatusException, StatusExceptionDict
from .tags import Tags, TagsDict
from .tags_request import TagsRequest, TagsRequestDict
from .template import Template, TemplateDict
from .test_invoke_authorizer_response import TestInvokeAuthorizerResponse, TestInvokeAuthorizerResponseDict
from .test_invoke_method_response import TestInvokeMethodResponse, TestInvokeMethodResponseDict
from .throttle_settings import ThrottleSettings, ThrottleSettingsDict
from .tls_config import TlsConfig, TlsConfigDict
from .tls_config_input import TlsConfigInput, TlsConfigInputDict
from .too_many_requests_exception import TooManyRequestsException, TooManyRequestsExceptionDict
from .too_many_requests_exception_error import TooManyRequestsExceptionError, TooManyRequestsExceptionErrorDict
from .unauthorized_exception import UnauthorizedException, UnauthorizedExceptionDict
from .unauthorized_exception_error import UnauthorizedExceptionError, UnauthorizedExceptionErrorDict
from .update_api_mapping_response import UpdateApiMappingResponse, UpdateApiMappingResponseDict
from .update_api_response import UpdateApiResponse, UpdateApiResponseDict
from .update_authorizer_response import UpdateAuthorizerResponse, UpdateAuthorizerResponseDict
from .update_deployment_response import UpdateDeploymentResponse, UpdateDeploymentResponseDict
from .update_domain_name_response import UpdateDomainNameResponse, UpdateDomainNameResponseDict
from .update_integration_response_response import (
    UpdateIntegrationResponseResponse,
    UpdateIntegrationResponseResponseDict,
)
from .update_integration_result import UpdateIntegrationResult, UpdateIntegrationResultDict
from .update_model_response import UpdateModelResponse, UpdateModelResponseDict
from .update_portal_product_response import UpdatePortalProductResponse, UpdatePortalProductResponseDict
from .update_portal_response import UpdatePortalResponse, UpdatePortalResponseDict
from .update_product_page_response import UpdateProductPageResponse, UpdateProductPageResponseDict
from .update_product_rest_endpoint_page_response import (
    UpdateProductRestEndpointPageResponse,
    UpdateProductRestEndpointPageResponseDict,
)
from .update_route_response_response import UpdateRouteResponseResponse, UpdateRouteResponseResponseDict
from .update_route_result import UpdateRouteResult, UpdateRouteResultDict
from .update_stage_response import UpdateStageResponse, UpdateStageResponseDict
from .update_vpc_link_response import UpdateVpcLinkResponse, UpdateVpcLinkResponseDict
from .usage import Usage, UsageDict
from .usage_plan import UsagePlan, UsagePlanDict
from .usage_plan_key import UsagePlanKey, UsagePlanKeyDict
from .usage_plan_keys import UsagePlanKeys, UsagePlanKeysDict
from .usage_plans import UsagePlans, UsagePlansDict
from .usageplans_keys_request import UsageplansKeysRequest, UsageplansKeysRequestDict
from .usageplans_keys_usage_request import UsageplansKeysUsageRequest, UsageplansKeysUsageRequestDict
from .usageplans_request import UsageplansRequest, UsageplansRequestDict
from .usageplans_request_update_usage_plan import UsageplansRequestUpdateUsagePlan, UsageplansRequestUpdateUsagePlanDict
from .v2_apis_authorizers_request import V2ApisAuthorizersRequest, V2ApisAuthorizersRequestDict
from .v2_apis_authorizers_request_update_authorizer import (
    V2ApisAuthorizersRequestUpdateAuthorizer,
    V2ApisAuthorizersRequestUpdateAuthorizerDict,
)
from .v2_apis_deployments_request import V2ApisDeploymentsRequest, V2ApisDeploymentsRequestDict
from .v2_apis_deployments_request_update_deployment import (
    V2ApisDeploymentsRequestUpdateDeployment,
    V2ApisDeploymentsRequestUpdateDeploymentDict,
)
from .v2_apis_integrations_integrationresponses_integration_response_id_request import (
    V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest,
    V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict,
)
from .v2_apis_integrations_integrationresponses_request import (
    V2ApisIntegrationsIntegrationresponsesRequest,
    V2ApisIntegrationsIntegrationresponsesRequestDict,
)
from .v2_apis_integrations_request import V2ApisIntegrationsRequest, V2ApisIntegrationsRequestDict
from .v2_apis_integrations_request_update_integration import (
    V2ApisIntegrationsRequestUpdateIntegration,
    V2ApisIntegrationsRequestUpdateIntegrationDict,
)
from .v2_apis_models_request import V2ApisModelsRequest, V2ApisModelsRequestDict
from .v2_apis_models_request_update_model import V2ApisModelsRequestUpdateModel, V2ApisModelsRequestUpdateModelDict
from .v2_apis_request import V2ApisRequest, V2ApisRequestDict
from .v2_apis_request_update_api import V2ApisRequestUpdateApi, V2ApisRequestUpdateApiDict
from .v2_apis_request_with_body import V2ApisRequestWithBody, V2ApisRequestWithBodyDict
from .v2_apis_routes_request import V2ApisRoutesRequest, V2ApisRoutesRequestDict
from .v2_apis_routes_request_update_route import V2ApisRoutesRequestUpdateRoute, V2ApisRoutesRequestUpdateRouteDict
from .v2_apis_routes_routeresponses_request import (
    V2ApisRoutesRouteresponsesRequest,
    V2ApisRoutesRouteresponsesRequestDict,
)
from .v2_apis_routes_routeresponses_route_response_id_request import (
    V2ApisRoutesRouteresponsesRouteResponseIdRequest,
    V2ApisRoutesRouteresponsesRouteResponseIdRequestDict,
)
from .v2_apis_stages_request import V2ApisStagesRequest, V2ApisStagesRequestDict
from .v2_apis_stages_request_update_stage import V2ApisStagesRequestUpdateStage, V2ApisStagesRequestUpdateStageDict
from .v2_domainnames_apimappings_request import V2DomainnamesApimappingsRequest, V2DomainnamesApimappingsRequestDict
from .v2_domainnames_apimappings_request_update_api_mapping import (
    V2DomainnamesApimappingsRequestUpdateApiMapping,
    V2DomainnamesApimappingsRequestUpdateApiMappingDict,
)
from .v2_domainnames_request import V2DomainnamesRequest, V2DomainnamesRequestDict
from .v2_domainnames_request_update_domain_name import (
    V2DomainnamesRequestUpdateDomainName,
    V2DomainnamesRequestUpdateDomainNameDict,
)
from .v2_domainnames_routingrules_request import V2DomainnamesRoutingrulesRequest, V2DomainnamesRoutingrulesRequestDict
from .v2_domainnames_routingrules_request_put_routing_rule import (
    V2DomainnamesRoutingrulesRequestPutRoutingRule,
    V2DomainnamesRoutingrulesRequestPutRoutingRuleDict,
)
from .v2_portalproducts_productpages_request import (
    V2PortalproductsProductpagesRequest,
    V2PortalproductsProductpagesRequestDict,
)
from .v2_portalproducts_productpages_request_update_product_page import (
    V2PortalproductsProductpagesRequestUpdateProductPage,
    V2PortalproductsProductpagesRequestUpdateProductPageDict,
)
from .v2_portalproducts_productrestendpointpages_request import (
    V2PortalproductsProductrestendpointpagesRequest,
    V2PortalproductsProductrestendpointpagesRequestDict,
)
from .v2_portalproducts_productrestendpointpages_request_update_product_rest_endpoint_page import (
    V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage,
    V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict,
)
from .v2_portalproducts_request import V2PortalproductsRequest, V2PortalproductsRequestDict
from .v2_portalproducts_request_update_portal_product import (
    V2PortalproductsRequestUpdatePortalProduct,
    V2PortalproductsRequestUpdatePortalProductDict,
)
from .v2_portalproducts_sharingpolicy_request import (
    V2PortalproductsSharingpolicyRequest,
    V2PortalproductsSharingpolicyRequestDict,
)
from .v2_portals_publish_request import V2PortalsPublishRequest, V2PortalsPublishRequestDict
from .v2_portals_request import V2PortalsRequest, V2PortalsRequestDict
from .v2_portals_request_update_portal import V2PortalsRequestUpdatePortal, V2PortalsRequestUpdatePortalDict
from .v2_tags_request import V2TagsRequest, V2TagsRequestDict
from .v2_vpclinks_request import V2VpclinksRequest, V2VpclinksRequestDict
from .v2_vpclinks_request_update_vpc_link import V2VpclinksRequestUpdateVpcLink, V2VpclinksRequestUpdateVpcLinkDict
from .vpc_link import VpcLink, VpcLinkDict
from .vpc_links import VpcLinks, VpcLinksDict
from .vpclinks_request import VpclinksRequest, VpclinksRequestDict
from .vpclinks_request_update_vpc_link import VpclinksRequestUpdateVpcLink, VpclinksRequestUpdateVpcLinkDict

__all__ = [
    "enums",
    "AccessDeniedException",
    "AccessDeniedExceptionDict",
    "AccessDeniedExceptionError",
    "AccessDeniedExceptionErrorDict",
    "AccessLogSettings",
    "AccessLogSettingsDict",
    "Account",
    "AccountDict",
    "AccountRequest",
    "AccountRequestDict",
    "AcmManaged",
    "AcmManagedDict",
    "Api",
    "ApiDict",
    "ApiKey",
    "ApiKeyDict",
    "ApiKeyIds",
    "ApiKeyIdsDict",
    "ApiKeys",
    "ApiKeysDict",
    "ApiMapping",
    "ApiMappingDict",
    "ApiStage",
    "ApiStageDict",
    "ApigatewayAccessLogSettings",
    "ApigatewayAccessLogSettingsDict",
    "ApigatewayAuthorizer",
    "ApigatewayAuthorizerDict",
    "ApigatewayBadRequestException",
    "ApigatewayBadRequestExceptionDict",
    "ApigatewayBadRequestExceptionError",
    "ApigatewayBadRequestExceptionErrorDict",
    "ApigatewayConflictException",
    "ApigatewayConflictExceptionDict",
    "ApigatewayConflictExceptionError",
    "ApigatewayConflictExceptionErrorDict",
    "ApigatewayDeployment",
    "ApigatewayDeploymentDict",
    "ApigatewayDomainName",
    "ApigatewayDomainNameDict",
    "ApigatewayIntegration",
    "ApigatewayIntegrationDict",
    "ApigatewayIntegrationResponse",
    "ApigatewayIntegrationResponseDict",
    "ApigatewayModel",
    "ApigatewayModelDict",
    "ApigatewayMutualTlsAuthentication",
    "ApigatewayMutualTlsAuthenticationDict",
    "ApigatewayMutualTlsAuthenticationInput",
    "ApigatewayMutualTlsAuthenticationInputDict",
    "ApigatewayNotFoundException",
    "ApigatewayNotFoundExceptionDict",
    "ApigatewayNotFoundExceptionError",
    "ApigatewayNotFoundExceptionErrorDict",
    "ApigatewayStage",
    "ApigatewayStageDict",
    "ApigatewayTlsConfig",
    "ApigatewayTlsConfigDict",
    "ApigatewayTooManyRequestsException",
    "ApigatewayTooManyRequestsExceptionDict",
    "ApigatewayTooManyRequestsExceptionError",
    "ApigatewayTooManyRequestsExceptionErrorDict",
    "ApigatewayVpcLink",
    "ApigatewayVpcLinkDict",
    "ApikeysRequest",
    "ApikeysRequestDict",
    "ApikeysRequestUpdateApiKey",
    "ApikeysRequestUpdateApiKeyDict",
    "Authorization",
    "AuthorizationDict",
    "Authorizer",
    "AuthorizerDict",
    "Authorizers",
    "AuthorizersDict",
    "BadRequestException",
    "BadRequestExceptionDict",
    "BadRequestExceptionError",
    "BadRequestExceptionErrorDict",
    "BasePathMapping",
    "BasePathMappingDict",
    "BasePathMappings",
    "BasePathMappingsDict",
    "CanarySettings",
    "CanarySettingsDict",
    "ClientCertificate",
    "ClientCertificateDict",
    "ClientCertificates",
    "ClientCertificatesDict",
    "ClientcertificatesRequest",
    "ClientcertificatesRequestDict",
    "ClientcertificatesRequestGenerateClientCertificate",
    "ClientcertificatesRequestGenerateClientCertificateDict",
    "CognitoConfig",
    "CognitoConfigDict",
    "ConflictException",
    "ConflictExceptionDict",
    "ConflictExceptionError",
    "ConflictExceptionErrorDict",
    "Cors",
    "CorsDict",
    "CreateApiMappingResponse",
    "CreateApiMappingResponseDict",
    "CreateApiResponse",
    "CreateApiResponseDict",
    "CreateAuthorizerResponse",
    "CreateAuthorizerResponseDict",
    "CreateDeploymentResponse",
    "CreateDeploymentResponseDict",
    "CreateDomainNameResponse",
    "CreateDomainNameResponseDict",
    "CreateIntegrationResponseResponse",
    "CreateIntegrationResponseResponseDict",
    "CreateIntegrationResult",
    "CreateIntegrationResultDict",
    "CreateModelResponse",
    "CreateModelResponseDict",
    "CreatePortalProductResponse",
    "CreatePortalProductResponseDict",
    "CreatePortalResponse",
    "CreatePortalResponseDict",
    "CreateProductPageResponse",
    "CreateProductPageResponseDict",
    "CreateProductRestEndpointPageResponse",
    "CreateProductRestEndpointPageResponseDict",
    "CreateRouteResponseResponse",
    "CreateRouteResponseResponseDict",
    "CreateRouteResult",
    "CreateRouteResultDict",
    "CreateRoutingRuleResponse",
    "CreateRoutingRuleResponseDict",
    "CreateStageResponse",
    "CreateStageResponseDict",
    "CreateVpcLinkResponse",
    "CreateVpcLinkResponseDict",
    "CustomColors",
    "CustomColorsDict",
    "Deployment",
    "DeploymentCanarySettings",
    "DeploymentCanarySettingsDict",
    "DeploymentDict",
    "Deployments",
    "DeploymentsDict",
    "DisplayContent",
    "DisplayContentDict",
    "DisplayContentOverrides",
    "DisplayContentOverridesDict",
    "DisplayOrder",
    "DisplayOrderDict",
    "DocumentationPart",
    "DocumentationPartDict",
    "DocumentationPartIds",
    "DocumentationPartIdsDict",
    "DocumentationPartLocation",
    "DocumentationPartLocationDict",
    "DocumentationParts",
    "DocumentationPartsDict",
    "DocumentationVersion",
    "DocumentationVersionDict",
    "DocumentationVersions",
    "DocumentationVersionsDict",
    "DomainName",
    "DomainNameAccessAssociation",
    "DomainNameAccessAssociationDict",
    "DomainNameAccessAssociations",
    "DomainNameAccessAssociationsDict",
    "DomainNameConfiguration",
    "DomainNameConfigurationDict",
    "DomainNameDict",
    "DomainNames",
    "DomainNamesDict",
    "DomainnameaccessassociationsRequest",
    "DomainnameaccessassociationsRequestDict",
    "DomainnamesBasepathmappingsRequest",
    "DomainnamesBasepathmappingsRequestDict",
    "DomainnamesBasepathmappingsRequestUpdateBasePathMapping",
    "DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict",
    "DomainnamesRequest",
    "DomainnamesRequestDict",
    "DomainnamesRequestUpdateDomainName",
    "DomainnamesRequestUpdateDomainNameDict",
    "EndpointConfiguration",
    "EndpointConfigurationDict",
    "EndpointConfigurationRequest",
    "EndpointConfigurationRequestDict",
    "EndpointConfigurationResponse",
    "EndpointConfigurationResponseDict",
    "EndpointDisplayContent",
    "EndpointDisplayContentDict",
    "EndpointDisplayContentResponse",
    "EndpointDisplayContentResponseDict",
    "ExportApiResponse",
    "ExportApiResponseDict",
    "ExportResponse",
    "ExportResponseDict",
    "GatewayResponse",
    "GatewayResponseDict",
    "GatewayResponses",
    "GatewayResponsesDict",
    "GetApiMappingResponse",
    "GetApiMappingResponseDict",
    "GetApiMappingsResponse",
    "GetApiMappingsResponseDict",
    "GetApiResponse",
    "GetApiResponseDict",
    "GetApisResponse",
    "GetApisResponseDict",
    "GetAuthorizerResponse",
    "GetAuthorizerResponseDict",
    "GetAuthorizersResponse",
    "GetAuthorizersResponseDict",
    "GetConnectionResponse",
    "GetConnectionResponseDict",
    "GetDeploymentResponse",
    "GetDeploymentResponseDict",
    "GetDeploymentsResponse",
    "GetDeploymentsResponseDict",
    "GetDomainNameResponse",
    "GetDomainNameResponseDict",
    "GetDomainNamesResponse",
    "GetDomainNamesResponseDict",
    "GetIntegrationResponseResponse",
    "GetIntegrationResponseResponseDict",
    "GetIntegrationResponsesResponse",
    "GetIntegrationResponsesResponseDict",
    "GetIntegrationResult",
    "GetIntegrationResultDict",
    "GetIntegrationsResponse",
    "GetIntegrationsResponseDict",
    "GetModelResponse",
    "GetModelResponseDict",
    "GetModelTemplateResponse",
    "GetModelTemplateResponseDict",
    "GetModelsResponse",
    "GetModelsResponseDict",
    "GetPortalProductResponse",
    "GetPortalProductResponseDict",
    "GetPortalProductSharingPolicyResponse",
    "GetPortalProductSharingPolicyResponseDict",
    "GetPortalResponse",
    "GetPortalResponseDict",
    "GetProductPageResponse",
    "GetProductPageResponseDict",
    "GetProductRestEndpointPageResponse",
    "GetProductRestEndpointPageResponseDict",
    "GetRouteResponseResponse",
    "GetRouteResponseResponseDict",
    "GetRouteResponsesResponse",
    "GetRouteResponsesResponseDict",
    "GetRouteResult",
    "GetRouteResultDict",
    "GetRoutesResponse",
    "GetRoutesResponseDict",
    "GetRoutingRuleResponse",
    "GetRoutingRuleResponseDict",
    "GetStageResponse",
    "GetStageResponseDict",
    "GetStagesResponse",
    "GetStagesResponseDict",
    "GetTagsResponse",
    "GetTagsResponseDict",
    "GetVpcLinkResponse",
    "GetVpcLinkResponseDict",
    "GetVpcLinksResponse",
    "GetVpcLinksResponseDict",
    "IdentifierParts",
    "IdentifierPartsDict",
    "Identity",
    "IdentityDict",
    "ImportApiResponse",
    "ImportApiResponseDict",
    "Integration",
    "IntegrationAmazonApiGatewayMethodsApi",
    "IntegrationAmazonApiGatewayMethodsApiDict",
    "IntegrationDict",
    "IntegrationResponse",
    "IntegrationResponseAmazonApiGatewayMethodsApi",
    "IntegrationResponseAmazonApiGatewayMethodsApiDict",
    "IntegrationResponseDict",
    "JwtConfiguration",
    "JwtConfigurationDict",
    "LimitExceededException",
    "LimitExceededExceptionDict",
    "LimitExceededExceptionError",
    "LimitExceededExceptionErrorDict",
    "ListPortalProductsResponse",
    "ListPortalProductsResponseDict",
    "ListPortalsResponse",
    "ListPortalsResponseDict",
    "ListProductPagesResponse",
    "ListProductPagesResponseDict",
    "ListProductRestEndpointPagesResponse",
    "ListProductRestEndpointPagesResponseDict",
    "ListRoutingRulesResponse",
    "ListRoutingRulesResponseDict",
    "Method",
    "MethodDict",
    "MethodResponse",
    "MethodResponseDict",
    "MethodSetting",
    "MethodSettingDict",
    "MethodSnapshot",
    "MethodSnapshotDict",
    "Model",
    "ModelDict",
    "ModelsModel",
    "ModelsModelDict",
    "MutualTlsAuthentication",
    "MutualTlsAuthenticationDict",
    "MutualTlsAuthenticationInput",
    "MutualTlsAuthenticationInputDict",
    "NotFoundException",
    "NotFoundExceptionDict",
    "NotFoundExceptionError",
    "NotFoundExceptionErrorDict",
    "ParameterConstraints",
    "ParameterConstraintsDict",
    "PatchOperation",
    "PatchOperationDict",
    "PayloadTooLargeException",
    "PayloadTooLargeExceptionDict",
    "PayloadTooLargeExceptionError",
    "PayloadTooLargeExceptionErrorDict",
    "PortalContent",
    "PortalContentDict",
    "PortalProductSummary",
    "PortalProductSummaryDict",
    "PortalSummary",
    "PortalSummaryDict",
    "PortalTheme",
    "PortalThemeDict",
    "Preview",
    "PreviewDict",
    "ProductPageSummaryNoBody",
    "ProductPageSummaryNoBodyDict",
    "ProductRestEndpointPageSummaryNoBody",
    "ProductRestEndpointPageSummaryNoBodyDict",
    "PutRoutingRuleResponse",
    "PutRoutingRuleResponseDict",
    "QuotaSettings",
    "QuotaSettingsDict",
    "ReimportApiResponse",
    "ReimportApiResponseDict",
    "RequestValidator",
    "RequestValidatorDict",
    "RequestValidators",
    "RequestValidatorsDict",
    "Resource",
    "ResourceDict",
    "Resources",
    "ResourcesDict",
    "RestApi",
    "RestApiDict",
    "RestApis",
    "RestApisDict",
    "RestEndpointIdentifier",
    "RestEndpointIdentifierDict",
    "RestapisAuthorizersRequest",
    "RestapisAuthorizersRequestDict",
    "RestapisAuthorizersRequestTestInvokeAuthorizer",
    "RestapisAuthorizersRequestTestInvokeAuthorizerDict",
    "RestapisAuthorizersRequestUpdateAuthorizer",
    "RestapisAuthorizersRequestUpdateAuthorizerDict",
    "RestapisDeploymentsRequest",
    "RestapisDeploymentsRequestDict",
    "RestapisDeploymentsRequestUpdateDeployment",
    "RestapisDeploymentsRequestUpdateDeploymentDict",
    "RestapisDocumentationPartsRequest",
    "RestapisDocumentationPartsRequestDict",
    "RestapisDocumentationPartsRequestUpdateDocumentationPart",
    "RestapisDocumentationPartsRequestUpdateDocumentationPartDict",
    "RestapisDocumentationVersionsRequest",
    "RestapisDocumentationVersionsRequestDict",
    "RestapisDocumentationVersionsRequestUpdateDocumentationVersion",
    "RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict",
    "RestapisGatewayresponsesRequest",
    "RestapisGatewayresponsesRequestDict",
    "RestapisGatewayresponsesRequestUpdateGatewayResponse",
    "RestapisGatewayresponsesRequestUpdateGatewayResponseDict",
    "RestapisModelsRequest",
    "RestapisModelsRequestDict",
    "RestapisModelsRequestUpdateModel",
    "RestapisModelsRequestUpdateModelDict",
    "RestapisRequest",
    "RestapisRequestDict",
    "RestapisRequestUpdateRestApi",
    "RestapisRequestUpdateRestApiDict",
    "RestapisRequestvalidatorsRequest",
    "RestapisRequestvalidatorsRequestDict",
    "RestapisRequestvalidatorsRequestUpdateRequestValidator",
    "RestapisRequestvalidatorsRequestUpdateRequestValidatorDict",
    "RestapisResourcesMethodsHttpMethodIntegrationRequest",
    "RestapisResourcesMethodsHttpMethodIntegrationRequestDict",
    "RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration",
    "RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict",
    "RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest",
    "RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict",
    "RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd",
    "RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict",
    "RestapisResourcesMethodsHttpMethodRequest",
    "RestapisResourcesMethodsHttpMethodRequestDict",
    "RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod",
    "RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict",
    "RestapisResourcesMethodsHttpMethodRequestUpdateMethod",
    "RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict",
    "RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest",
    "RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict",
    "RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse",
    "RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict",
    "RestapisResourcesRequest",
    "RestapisResourcesRequestDict",
    "RestapisResourcesRequestUpdateResource",
    "RestapisResourcesRequestUpdateResourceDict",
    "RestapisStagesRequest",
    "RestapisStagesRequestDict",
    "RestapisStagesRequestUpdateStage",
    "RestapisStagesRequestUpdateStageDict",
    "Route",
    "RouteDict",
    "RouteResponse",
    "RouteResponseDict",
    "RouteSettings",
    "RouteSettingsDict",
    "RoutingRule",
    "RoutingRuleAction",
    "RoutingRuleActionDict",
    "RoutingRuleActionInvokeApi",
    "RoutingRuleActionInvokeApiDict",
    "RoutingRuleCondition",
    "RoutingRuleConditionDict",
    "RoutingRuleDict",
    "RoutingRuleMatchBasePaths",
    "RoutingRuleMatchBasePathsDict",
    "RoutingRuleMatchHeaderValue",
    "RoutingRuleMatchHeaderValueDict",
    "RoutingRuleMatchHeaders",
    "RoutingRuleMatchHeadersDict",
    "SdkConfigurationProperty",
    "SdkConfigurationPropertyDict",
    "SdkResponse",
    "SdkResponseDict",
    "SdkType",
    "SdkTypeDict",
    "SdkTypes",
    "SdkTypesDict",
    "Section",
    "SectionDict",
    "ServiceUnavailableException",
    "ServiceUnavailableExceptionDict",
    "ServiceUnavailableExceptionError",
    "ServiceUnavailableExceptionErrorDict",
    "Stage",
    "StageDict",
    "StageKey",
    "StageKeyDict",
    "Stages",
    "StagesDict",
    "StatusException",
    "StatusExceptionDict",
    "Tags",
    "TagsDict",
    "TagsRequest",
    "TagsRequestDict",
    "Template",
    "TemplateDict",
    "TestInvokeAuthorizerResponse",
    "TestInvokeAuthorizerResponseDict",
    "TestInvokeMethodResponse",
    "TestInvokeMethodResponseDict",
    "ThrottleSettings",
    "ThrottleSettingsDict",
    "TlsConfig",
    "TlsConfigDict",
    "TlsConfigInput",
    "TlsConfigInputDict",
    "TooManyRequestsException",
    "TooManyRequestsExceptionDict",
    "TooManyRequestsExceptionError",
    "TooManyRequestsExceptionErrorDict",
    "UnauthorizedException",
    "UnauthorizedExceptionDict",
    "UnauthorizedExceptionError",
    "UnauthorizedExceptionErrorDict",
    "UpdateApiMappingResponse",
    "UpdateApiMappingResponseDict",
    "UpdateApiResponse",
    "UpdateApiResponseDict",
    "UpdateAuthorizerResponse",
    "UpdateAuthorizerResponseDict",
    "UpdateDeploymentResponse",
    "UpdateDeploymentResponseDict",
    "UpdateDomainNameResponse",
    "UpdateDomainNameResponseDict",
    "UpdateIntegrationResponseResponse",
    "UpdateIntegrationResponseResponseDict",
    "UpdateIntegrationResult",
    "UpdateIntegrationResultDict",
    "UpdateModelResponse",
    "UpdateModelResponseDict",
    "UpdatePortalProductResponse",
    "UpdatePortalProductResponseDict",
    "UpdatePortalResponse",
    "UpdatePortalResponseDict",
    "UpdateProductPageResponse",
    "UpdateProductPageResponseDict",
    "UpdateProductRestEndpointPageResponse",
    "UpdateProductRestEndpointPageResponseDict",
    "UpdateRouteResponseResponse",
    "UpdateRouteResponseResponseDict",
    "UpdateRouteResult",
    "UpdateRouteResultDict",
    "UpdateStageResponse",
    "UpdateStageResponseDict",
    "UpdateVpcLinkResponse",
    "UpdateVpcLinkResponseDict",
    "Usage",
    "UsageDict",
    "UsagePlan",
    "UsagePlanDict",
    "UsagePlanKey",
    "UsagePlanKeyDict",
    "UsagePlanKeys",
    "UsagePlanKeysDict",
    "UsagePlans",
    "UsagePlansDict",
    "UsageplansKeysRequest",
    "UsageplansKeysRequestDict",
    "UsageplansKeysUsageRequest",
    "UsageplansKeysUsageRequestDict",
    "UsageplansRequest",
    "UsageplansRequestDict",
    "UsageplansRequestUpdateUsagePlan",
    "UsageplansRequestUpdateUsagePlanDict",
    "V2ApisAuthorizersRequest",
    "V2ApisAuthorizersRequestDict",
    "V2ApisAuthorizersRequestUpdateAuthorizer",
    "V2ApisAuthorizersRequestUpdateAuthorizerDict",
    "V2ApisDeploymentsRequest",
    "V2ApisDeploymentsRequestDict",
    "V2ApisDeploymentsRequestUpdateDeployment",
    "V2ApisDeploymentsRequestUpdateDeploymentDict",
    "V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest",
    "V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict",
    "V2ApisIntegrationsIntegrationresponsesRequest",
    "V2ApisIntegrationsIntegrationresponsesRequestDict",
    "V2ApisIntegrationsRequest",
    "V2ApisIntegrationsRequestDict",
    "V2ApisIntegrationsRequestUpdateIntegration",
    "V2ApisIntegrationsRequestUpdateIntegrationDict",
    "V2ApisModelsRequest",
    "V2ApisModelsRequestDict",
    "V2ApisModelsRequestUpdateModel",
    "V2ApisModelsRequestUpdateModelDict",
    "V2ApisRequest",
    "V2ApisRequestDict",
    "V2ApisRequestUpdateApi",
    "V2ApisRequestUpdateApiDict",
    "V2ApisRequestWithBody",
    "V2ApisRequestWithBodyDict",
    "V2ApisRoutesRequest",
    "V2ApisRoutesRequestDict",
    "V2ApisRoutesRequestUpdateRoute",
    "V2ApisRoutesRequestUpdateRouteDict",
    "V2ApisRoutesRouteresponsesRequest",
    "V2ApisRoutesRouteresponsesRequestDict",
    "V2ApisRoutesRouteresponsesRouteResponseIdRequest",
    "V2ApisRoutesRouteresponsesRouteResponseIdRequestDict",
    "V2ApisStagesRequest",
    "V2ApisStagesRequestDict",
    "V2ApisStagesRequestUpdateStage",
    "V2ApisStagesRequestUpdateStageDict",
    "V2DomainnamesApimappingsRequest",
    "V2DomainnamesApimappingsRequestDict",
    "V2DomainnamesApimappingsRequestUpdateApiMapping",
    "V2DomainnamesApimappingsRequestUpdateApiMappingDict",
    "V2DomainnamesRequest",
    "V2DomainnamesRequestDict",
    "V2DomainnamesRequestUpdateDomainName",
    "V2DomainnamesRequestUpdateDomainNameDict",
    "V2DomainnamesRoutingrulesRequest",
    "V2DomainnamesRoutingrulesRequestDict",
    "V2DomainnamesRoutingrulesRequestPutRoutingRule",
    "V2DomainnamesRoutingrulesRequestPutRoutingRuleDict",
    "V2PortalproductsProductpagesRequest",
    "V2PortalproductsProductpagesRequestDict",
    "V2PortalproductsProductpagesRequestUpdateProductPage",
    "V2PortalproductsProductpagesRequestUpdateProductPageDict",
    "V2PortalproductsProductrestendpointpagesRequest",
    "V2PortalproductsProductrestendpointpagesRequestDict",
    "V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage",
    "V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict",
    "V2PortalproductsRequest",
    "V2PortalproductsRequestDict",
    "V2PortalproductsRequestUpdatePortalProduct",
    "V2PortalproductsRequestUpdatePortalProductDict",
    "V2PortalproductsSharingpolicyRequest",
    "V2PortalproductsSharingpolicyRequestDict",
    "V2PortalsPublishRequest",
    "V2PortalsPublishRequestDict",
    "V2PortalsRequest",
    "V2PortalsRequestDict",
    "V2PortalsRequestUpdatePortal",
    "V2PortalsRequestUpdatePortalDict",
    "V2TagsRequest",
    "V2TagsRequestDict",
    "V2VpclinksRequest",
    "V2VpclinksRequestDict",
    "V2VpclinksRequestUpdateVpcLink",
    "V2VpclinksRequestUpdateVpcLinkDict",
    "VpcLink",
    "VpcLinkDict",
    "VpcLinks",
    "VpcLinksDict",
    "VpclinksRequest",
    "VpclinksRequestDict",
    "VpclinksRequestUpdateVpcLink",
    "VpclinksRequestUpdateVpcLinkDict",
]
