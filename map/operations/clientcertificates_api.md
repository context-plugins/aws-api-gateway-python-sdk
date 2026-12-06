<!-- Generated file — do not edit; regenerated with the SDK. -->

# ClientcertificatesApi — operations

Accessor: `client.clientcertificates_api` · Source: `aws_api_gateway/apis/clientcertificates_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.clientcertificates_api.delete_client_certificate

- **Route**: `DELETE /clientcertificates/{clientCertificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_client_certificate(client_certificate_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `client_certificate_id`
- **Params**: `client_certificate_id` — path `clientCertificateId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteClientCertificateErrorBody]`
- **Error**: `DeleteClientCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteClientCertificateErrorBody` | `aws_api_gateway/errors/delete_client_certificate_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.clientcertificates_api.generate_client_certificate

- **Route**: `POST /clientcertificates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def generate_client_certificate(*, body: ClientcertificatesRequestGenerateClientCertificate | ClientcertificatesRequestGenerateClientCertificateDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ClientCertificate`
- **Returns (raw)**: `ApiResult[ClientCertificate, GenerateClientCertificateErrorBody]`
- **Error**: `GenerateClientCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClientcertificatesRequestGenerateClientCertificate` | `aws_api_gateway/models/clientcertificates_request_generate_client_certificate.py` |
| `ClientcertificatesRequestGenerateClientCertificateDict` | `aws_api_gateway/models/clientcertificates_request_generate_client_certificate.py` |
| `ClientCertificate` | `aws_api_gateway/models/client_certificate.py` |
| `GenerateClientCertificateErrorBody` | `aws_api_gateway/errors/generate_client_certificate_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

### client.clientcertificates_api.get_client_certificate

- **Route**: `GET /clientcertificates/{clientCertificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_client_certificate(client_certificate_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `client_certificate_id`
- **Params**: `client_certificate_id` — path `clientCertificateId`
- **Returns (parsed)**: `ClientCertificate`
- **Returns (raw)**: `ApiResult[ClientCertificate, GetClientCertificateErrorBody]`
- **Error**: `GetClientCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClientCertificate` | `aws_api_gateway/models/client_certificate.py` |
| `GetClientCertificateErrorBody` | `aws_api_gateway/errors/get_client_certificate_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.clientcertificates_api.get_client_certificates

- **Route**: `GET /clientcertificates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_client_certificates(*, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `position` — query · `limit` — query
- **Returns (parsed)**: `ClientCertificates`
- **Returns (raw)**: `ApiResult[ClientCertificates, GetClientCertificatesErrorBody]`
- **Error**: `GetClientCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClientCertificates` | `aws_api_gateway/models/client_certificates.py` |
| `GetClientCertificatesErrorBody` | `aws_api_gateway/errors/get_client_certificates_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `TooManyRequestsException` | `aws_api_gateway/models/too_many_requests_exception.py` |

### client.clientcertificates_api.update_client_certificate

- **Route**: `PATCH /clientcertificates/{clientCertificateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_client_certificate(client_certificate_id: str, *, body: ClientcertificatesRequest | ClientcertificatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `client_certificate_id`
- **Params**: `client_certificate_id` — path `clientCertificateId` · `body` — JSON body
- **Returns (parsed)**: `ClientCertificate`
- **Returns (raw)**: `ApiResult[ClientCertificate, UpdateClientCertificateErrorBody]`
- **Error**: `UpdateClientCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `UnauthorizedException` [401] · `NotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClientcertificatesRequest` | `aws_api_gateway/models/clientcertificates_request.py` |
| `ClientcertificatesRequestDict` | `aws_api_gateway/models/clientcertificates_request.py` |
| `ClientCertificate` | `aws_api_gateway/models/client_certificate.py` |
| `UpdateClientCertificateErrorBody` | `aws_api_gateway/errors/update_client_certificate_error.py` |
| `BadRequestException` | `aws_api_gateway/models/bad_request_exception.py` |
| `UnauthorizedException` | `aws_api_gateway/models/unauthorized_exception.py` |
| `NotFoundException` | `aws_api_gateway/models/not_found_exception.py` |
| `ConflictException` | `aws_api_gateway/models/conflict_exception.py` |
| `LimitExceededException` | `aws_api_gateway/models/limit_exceeded_exception.py` |

