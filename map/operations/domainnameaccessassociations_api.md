<!-- Generated file — do not edit; regenerated with the SDK. -->

# DomainnameaccessassociationsApi — operations

Accessor: `client.domainnameaccessassociations_api` · Source: `aws_api_gateway/apis/domainnameaccessassociations_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domainnameaccessassociations_api.create_domain_name_access_association

- **Route**: `POST /domainnameaccessassociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_domain_name_access_association(*, body: DomainnameaccessassociationsRequest | DomainnameaccessassociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DomainNameAccessAssociation`
- **Returns (raw)**: `ApiResult[DomainNameAccessAssociation, CreateDomainNameAccessAssociationErrorBody]`
- **Error**: `CreateDomainNameAccessAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainnameaccessassociationsRequest` | `aws_api_gateway/models/domainnameaccessassociations_request.py` |
| `DomainnameaccessassociationsRequestDict` | `aws_api_gateway/models/domainnameaccessassociations_request.py` |
| `DomainNameAccessAssociation` | `aws_api_gateway/models/domain_name_access_association.py` |
| `CreateDomainNameAccessAssociationErrorBody` | `aws_api_gateway/errors/create_domain_name_access_association_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.domainnameaccessassociations_api.delete_domain_name_access_association

- **Route**: `DELETE /domainnameaccessassociations/{domainNameAccessAssociationArn}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_domain_name_access_association(domain_name_access_association_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name_access_association_arn`
- **Params**: `domain_name_access_association_arn` — path `domainNameAccessAssociationArn`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDomainNameAccessAssociationErrorBody]`
- **Error**: `DeleteDomainNameAccessAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainNameAccessAssociationErrorBody` | `aws_api_gateway/errors/delete_domain_name_access_association_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.domainnameaccessassociations_api.get_domain_name_access_associations

- **Route**: `GET /domainnameaccessassociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_domain_name_access_associations(*, position: str | None = None, limit: int | None = None, resource_owner: ResourceOwnerOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `position` — query · `limit` — query · `resource_owner` — query `resourceOwner`
- **Returns (parsed)**: `DomainNameAccessAssociations`
- **Returns (raw)**: `ApiResult[DomainNameAccessAssociations, GetDomainNameAccessAssociationsErrorBody]`
- **Error**: `GetDomainNameAccessAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceOwnerOrStr` | `aws_api_gateway/models/enums/resource_owner.py` |
| `DomainNameAccessAssociations` | `aws_api_gateway/models/domain_name_access_associations.py` |
| `GetDomainNameAccessAssociationsErrorBody` | `aws_api_gateway/errors/get_domain_name_access_associations_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

