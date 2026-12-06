# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AwsApiGatewayClient](aws_api_gateway/client.py)

## ApiKeysApi

> Source: [ApiKeysApi](aws_api_gateway/apis/api_keys_api.py)

<details>
<summary><code>def create_api_key(*, body: ApikeysRequest | ApikeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiKey, CreateApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an ApiKey resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys_api.with_raw_response.create_api_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApiKeyErrorBody
```

**Async**

```python
result = await async_client.api_keys_api.with_raw_response.create_api_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApikeysRequest](aws_api_gateway/models/apikeys_request.py) \| [ApikeysRequestDict](aws_api_gateway/models/apikeys_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ApiKey](aws_api_gateway/models/api_key.py), [CreateApiKeyErrorBody](aws_api_gateway/errors/create_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiKey](aws_api_gateway/models/api_key.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateApiKeyErrorBody](aws_api_gateway/errors/create_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_api_key(api_key: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the ApiKey resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys_api.with_raw_response.delete_api_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiKeyErrorBody
```

**Async**

```python
result = await async_client.api_keys_api.with_raw_response.delete_api_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_key</code> | <code>str</code> | The identifier of the ApiKey resource to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteApiKeyErrorBody](aws_api_gateway/errors/delete_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteApiKeyErrorBody](aws_api_gateway/errors/delete_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_key(api_key: str, *, include_value: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiKey, GetApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the current ApiKey resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys_api.with_raw_response.get_api_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiKeyErrorBody
```

**Async**

```python
result = await async_client.api_keys_api.with_raw_response.get_api_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_key</code> | <code>str</code> | The identifier of the ApiKey resource. |
| <code>include_value</code> | <code>bool \| None</code> | A boolean flag to specify whether (true) or not (false) the result contains the key value.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ApiKey](aws_api_gateway/models/api_key.py), [GetApiKeyErrorBody](aws_api_gateway/errors/get_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiKey](aws_api_gateway/models/api_key.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetApiKeyErrorBody](aws_api_gateway/errors/get_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_keys(*, position: str | None = None, limit: int | None = None, name: str | None = None, customer_id: str | None = None, include_values: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiKeys, GetApiKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the current ApiKeys resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys_api.with_raw_response.get_api_keys()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKeys
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiKeysErrorBody
```

**Async**

```python
result = await async_client.api_keys_api.with_raw_response.get_api_keys()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKeys
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | The name of queried API keys.<br>**Default**: <code>None</code> |
| <code>customer_id</code> | <code>str \| None</code> | The identifier of a customer in Amazon Web Services Marketplace or an external system, such as a developer portal.<br>**Default**: <code>None</code> |
| <code>include_values</code> | <code>bool \| None</code> | A boolean flag to specify whether (true) or not (false) the result contains key values.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ApiKeys](aws_api_gateway/models/api_keys.py), [GetApiKeysErrorBody](aws_api_gateway/errors/get_api_keys_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiKeys](aws_api_gateway/models/api_keys.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetApiKeysErrorBody](aws_api_gateway/errors/get_api_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_api_keys(format_: FormatOrStr, *, failonwarnings: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiKeyIds, ImportApiKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Import API keys from an external source, such as a CSV-formatted file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys_api.with_raw_response.import_api_keys(Format.CSV)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKeyIds
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportApiKeysErrorBody
```

**Async**

```python
result = await async_client.api_keys_api.with_raw_response.import_api_keys(Format.CSV)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKeyIds
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportApiKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>format_</code> | <code>[FormatOrStr](aws_api_gateway/models/enums/format.py)</code> | A query parameter to specify the input format to imported API keys. Currently, only the csv format is supported. |
| <code>failonwarnings</code> | <code>bool \| None</code> | A query parameter to indicate whether to rollback ApiKey importation (true) or not (false) when error is encountered.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ApiKeyIds](aws_api_gateway/models/api_key_ids.py), [ImportApiKeysErrorBody](aws_api_gateway/errors/import_api_keys_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiKeyIds](aws_api_gateway/models/api_key_ids.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportApiKeysErrorBody](aws_api_gateway/errors/import_api_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_api_key(api_key: str, *, body: ApikeysRequestUpdateApiKey | ApikeysRequestUpdateApiKeyDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiKey, UpdateApiKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about an ApiKey resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.api_keys_api.with_raw_response.update_api_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApiKeyErrorBody
```

**Async**

```python
result = await async_client.api_keys_api.with_raw_response.update_api_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApiKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_key</code> | <code>str</code> | The identifier of the ApiKey resource to be updated. |
| <code>body</code> | <code>[ApikeysRequestUpdateApiKey](aws_api_gateway/models/apikeys_request_update_api_key.py) \| [ApikeysRequestUpdateApiKeyDict](aws_api_gateway/models/apikeys_request_update_api_key.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ApiKey](aws_api_gateway/models/api_key.py), [UpdateApiKeyErrorBody](aws_api_gateway/errors/update_api_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiKey](aws_api_gateway/models/api_key.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateApiKeyErrorBody](aws_api_gateway/errors/update_api_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Apimappings

> Source: [Apimappings](aws_api_gateway/apis/apimappings.py)

<details>
<summary><code>def create_api_mapping(domain_name: str, *, body: V2DomainnamesApimappingsRequest | V2DomainnamesApimappingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateApiMappingResponse, CreateApiMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an API mapping.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apimappings.with_raw_response.create_api_mapping("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateApiMappingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApiMappingErrorBody
```

**Async**

```python
result = await async_client.apimappings.with_raw_response.create_api_mapping("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateApiMappingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApiMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>body</code> | <code>[V2DomainnamesApimappingsRequest](aws_api_gateway/models/v2_domainnames_apimappings_request.py) \| [V2DomainnamesApimappingsRequestDict](aws_api_gateway/models/v2_domainnames_apimappings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateApiMappingResponse](aws_api_gateway/models/create_api_mapping_response.py), [CreateApiMappingErrorBody](aws_api_gateway/errors/create_api_mapping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateApiMappingResponse](aws_api_gateway/models/create_api_mapping_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateApiMappingErrorBody](aws_api_gateway/errors/create_api_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_api_mapping(api_mapping_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteApiMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an API mapping.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apimappings.with_raw_response.delete_api_mapping("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiMappingErrorBody
```

**Async**

```python
result = await async_client.apimappings.with_raw_response.delete_api_mapping(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_mapping_id</code> | <code>str</code> | The API mapping identifier. |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteApiMappingErrorBody](aws_api_gateway/errors/delete_api_mapping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteApiMappingErrorBody](aws_api_gateway/errors/delete_api_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_mapping(api_mapping_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetApiMappingResponse, GetApiMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an API mapping.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apimappings.with_raw_response.get_api_mapping("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApiMappingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiMappingErrorBody
```

**Async**

```python
result = await async_client.apimappings.with_raw_response.get_api_mapping("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApiMappingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_mapping_id</code> | <code>str</code> | The API mapping identifier. |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetApiMappingResponse](aws_api_gateway/models/get_api_mapping_response.py), [GetApiMappingErrorBody](aws_api_gateway/errors/get_api_mapping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetApiMappingResponse](aws_api_gateway/models/get_api_mapping_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetApiMappingErrorBody](aws_api_gateway/errors/get_api_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_mappings(domain_name: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetApiMappingsResponse, GetApiMappingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets API mappings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apimappings.with_raw_response.get_api_mappings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApiMappingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiMappingsErrorBody
```

**Async**

```python
result = await async_client.apimappings.with_raw_response.get_api_mappings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApiMappingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiMappingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetApiMappingsResponse](aws_api_gateway/models/get_api_mappings_response.py), [GetApiMappingsErrorBody](aws_api_gateway/errors/get_api_mappings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetApiMappingsResponse](aws_api_gateway/models/get_api_mappings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetApiMappingsErrorBody](aws_api_gateway/errors/get_api_mappings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_api_mapping(api_mapping_id: str, domain_name: str, *, body: V2DomainnamesApimappingsRequestUpdateApiMapping | V2DomainnamesApimappingsRequestUpdateApiMappingDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateApiMappingResponse, UpdateApiMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The API mapping.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apimappings.with_raw_response.update_api_mapping("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateApiMappingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApiMappingErrorBody
```

**Async**

```python
result = await async_client.apimappings.with_raw_response.update_api_mapping(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateApiMappingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApiMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_mapping_id</code> | <code>str</code> | The API mapping identifier. |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>body</code> | <code>[V2DomainnamesApimappingsRequestUpdateApiMapping](aws_api_gateway/models/v2_domainnames_apimappings_request_update_api_mapping.py) \| [V2DomainnamesApimappingsRequestUpdateApiMappingDict](aws_api_gateway/models/v2_domainnames_apimappings_request_update_api_mapping.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateApiMappingResponse](aws_api_gateway/models/update_api_mapping_response.py), [UpdateApiMappingErrorBody](aws_api_gateway/errors/update_api_mapping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateApiMappingResponse](aws_api_gateway/models/update_api_mapping_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateApiMappingErrorBody](aws_api_gateway/errors/update_api_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ApisApi

> Source: [ApisApi](aws_api_gateway/apis/apis_api.py)

<details>
<summary><code>def create_api(*, body: V2ApisRequest | V2ApisRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateApiResponse, CreateApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Api resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apis_api.with_raw_response.create_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApiErrorBody
```

**Async**

```python
result = await async_client.apis_api.with_raw_response.create_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V2ApisRequest](aws_api_gateway/models/v2_apis_request.py) \| [V2ApisRequestDict](aws_api_gateway/models/v2_apis_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateApiResponse](aws_api_gateway/models/create_api_response.py), [CreateApiErrorBody](aws_api_gateway/errors/create_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateApiResponse](aws_api_gateway/models/create_api_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateApiErrorBody](aws_api_gateway/errors/create_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_api(api_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Api resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apis_api.with_raw_response.delete_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiErrorBody
```

**Async**

```python
result = await async_client.apis_api.with_raw_response.delete_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteApiErrorBody](aws_api_gateway/errors/delete_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteApiErrorBody](aws_api_gateway/errors/delete_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api(api_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetApiResponse, GetApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an Api resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apis_api.with_raw_response.get_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiErrorBody
```

**Async**

```python
result = await async_client.apis_api.with_raw_response.get_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetApiResponse](aws_api_gateway/models/get_api_response.py), [GetApiErrorBody](aws_api_gateway/errors/get_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetApiResponse](aws_api_gateway/models/get_api_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetApiErrorBody](aws_api_gateway/errors/get_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_apis(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetApisResponse, GetApisErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a collection of Api resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apis_api.with_raw_response.get_apis()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApisResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApisErrorBody
```

**Async**

```python
result = await async_client.apis_api.with_raw_response.get_apis()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetApisResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetApisResponse](aws_api_gateway/models/get_apis_response.py), [GetApisErrorBody](aws_api_gateway/errors/get_apis_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetApisResponse](aws_api_gateway/models/get_apis_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetApisErrorBody](aws_api_gateway/errors/get_apis_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_api(*, basepath: str | None = None, fail_on_warnings: bool | None = None, body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ImportApiResponse, ImportApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apis_api.with_raw_response.import_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportApiErrorBody
```

**Async**

```python
result = await async_client.apis_api.with_raw_response.import_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>basepath</code> | <code>str \| None</code> | Specifies how to interpret the base path of the API during import. Valid values are ignore, prepend, and split. The default value is ignore. To learn more, see Set the OpenAPI basePath Property. Supported only for HTTP APIs.<br>**Default**: <code>None</code> |
| <code>fail_on_warnings</code> | <code>bool \| None</code> | Specifies whether to rollback the API creation when a warning is encountered. By default, API creation continues if a warning is encountered.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2ApisRequestWithBody](aws_api_gateway/models/v2_apis_request_with_body.py) \| [V2ApisRequestWithBodyDict](aws_api_gateway/models/v2_apis_request_with_body.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ImportApiResponse](aws_api_gateway/models/import_api_response.py), [ImportApiErrorBody](aws_api_gateway/errors/import_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ImportApiResponse](aws_api_gateway/models/import_api_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportApiErrorBody](aws_api_gateway/errors/import_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reimport_api(api_id: str, *, basepath: str | None = None, fail_on_warnings: bool | None = None, body: V2ApisRequestWithBody | V2ApisRequestWithBodyDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ReimportApiResponse, ReimportApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Puts an Api resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apis_api.with_raw_response.reimport_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReimportApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReimportApiErrorBody
```

**Async**

```python
result = await async_client.apis_api.with_raw_response.reimport_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReimportApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReimportApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>basepath</code> | <code>str \| None</code> | Specifies how to interpret the base path of the API during import. Valid values are ignore, prepend, and split. The default value is ignore. To learn more, see Set the OpenAPI basePath Property. Supported only for HTTP APIs.<br>**Default**: <code>None</code> |
| <code>fail_on_warnings</code> | <code>bool \| None</code> | Specifies whether to rollback the API creation when a warning is encountered. By default, API creation continues if a warning is encountered.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2ApisRequestWithBody](aws_api_gateway/models/v2_apis_request_with_body.py) \| [V2ApisRequestWithBodyDict](aws_api_gateway/models/v2_apis_request_with_body.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ReimportApiResponse](aws_api_gateway/models/reimport_api_response.py), [ReimportApiErrorBody](aws_api_gateway/errors/reimport_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ReimportApiResponse](aws_api_gateway/models/reimport_api_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ReimportApiErrorBody](aws_api_gateway/errors/reimport_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_api(api_id: str, *, body: V2ApisRequestUpdateApi | V2ApisRequestUpdateApiDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateApiResponse, UpdateApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an Api resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.apis_api.with_raw_response.update_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApiErrorBody
```

**Async**

```python
result = await async_client.apis_api.with_raw_response.update_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>body</code> | <code>[V2ApisRequestUpdateApi](aws_api_gateway/models/v2_apis_request_update_api.py) \| [V2ApisRequestUpdateApiDict](aws_api_gateway/models/v2_apis_request_update_api.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateApiResponse](aws_api_gateway/models/update_api_response.py), [UpdateApiErrorBody](aws_api_gateway/errors/update_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateApiResponse](aws_api_gateway/models/update_api_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateApiErrorBody](aws_api_gateway/errors/update_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AuthorizersApi

> Source: [AuthorizersApi](aws_api_gateway/apis/authorizers_api.py)

<details>
<summary><code>def create_authorizer(rest_api_id: str, *, body: RestapisAuthorizersRequest | RestapisAuthorizersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Authorizer, CreateAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a new Authorizer resource to an existing RestApi resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.create_authorizer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Authorizer
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAuthorizerErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.create_authorizer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Authorizer
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>body</code> | <code>[RestapisAuthorizersRequest](aws_api_gateway/models/restapis_authorizers_request.py) \| [RestapisAuthorizersRequestDict](aws_api_gateway/models/restapis_authorizers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Authorizer](aws_api_gateway/models/authorizer.py), [CreateAuthorizerErrorBody](aws_api_gateway/errors/create_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Authorizer](aws_api_gateway/models/authorizer.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAuthorizerErrorBody](aws_api_gateway/errors/create_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_authorizer_amazon_api_gateway_authorizers_api(api_id: str, *, body: V2ApisAuthorizersRequest | V2ApisAuthorizersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAuthorizerResponse, CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Authorizer for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.create_authorizer_amazon_api_gateway_authorizers_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.create_authorizer_amazon_api_gateway_authorizers_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>body</code> | <code>[V2ApisAuthorizersRequest](aws_api_gateway/models/v2_apis_authorizers_request.py) \| [V2ApisAuthorizersRequestDict](aws_api_gateway/models/v2_apis_authorizers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateAuthorizerResponse](aws_api_gateway/models/create_authorizer_response.py), [CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody](aws_api_gateway/errors/create_authorizer_amazon_api_gateway_authorizers_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAuthorizerResponse](aws_api_gateway/models/create_authorizer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody](aws_api_gateway/errors/create_authorizer_amazon_api_gateway_authorizers_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_authorizer(rest_api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing Authorizer resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.delete_authorizer("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAuthorizerErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.delete_authorizer(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>authorizer_id</code> | <code>str</code> | The identifier of the Authorizer resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteAuthorizerErrorBody](aws_api_gateway/errors/delete_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAuthorizerErrorBody](aws_api_gateway/errors/delete_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_authorizer_amazon_api_gateway_authorizers_api(api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Authorizer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.delete_authorizer_amazon_api_gateway_authorizers_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.delete_authorizer_amazon_api_gateway_authorizers_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>authorizer_id</code> | <code>str</code> | The authorizer identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody](aws_api_gateway/errors/delete_authorizer_amazon_api_gateway_authorizers_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAuthorizerAmazonApiGatewayAuthorizersApiErrorBody](aws_api_gateway/errors/delete_authorizer_amazon_api_gateway_authorizers_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_authorizer(rest_api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Authorizer, GetAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describe an existing Authorizer resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.get_authorizer("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Authorizer
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizerErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.get_authorizer(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Authorizer
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>authorizer_id</code> | <code>str</code> | The identifier of the Authorizer resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Authorizer](aws_api_gateway/models/authorizer.py), [GetAuthorizerErrorBody](aws_api_gateway/errors/get_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Authorizer](aws_api_gateway/models/authorizer.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAuthorizerErrorBody](aws_api_gateway/errors/get_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_authorizer_amazon_api_gateway_authorizers_api(api_id: str, authorizer_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAuthorizerResponse, GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an Authorizer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.get_authorizer_amazon_api_gateway_authorizers_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.get_authorizer_amazon_api_gateway_authorizers_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>authorizer_id</code> | <code>str</code> | The authorizer identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetAuthorizerResponse](aws_api_gateway/models/get_authorizer_response.py), [GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody](aws_api_gateway/errors/get_authorizer_amazon_api_gateway_authorizers_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAuthorizerResponse](aws_api_gateway/models/get_authorizer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAuthorizerAmazonApiGatewayAuthorizersApiErrorBody](aws_api_gateway/errors/get_authorizer_amazon_api_gateway_authorizers_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_authorizers(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Authorizers, GetAuthorizersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describe an existing Authorizers resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.get_authorizers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Authorizers
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizersErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.get_authorizers("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Authorizers
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Authorizers](aws_api_gateway/models/authorizers.py), [GetAuthorizersErrorBody](aws_api_gateway/errors/get_authorizers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Authorizers](aws_api_gateway/models/authorizers.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAuthorizersErrorBody](aws_api_gateway/errors/get_authorizers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_authorizers_amazon_api_gateway_authorizers_api(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAuthorizersResponse, GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the Authorizers for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.get_authorizers_amazon_api_gateway_authorizers_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAuthorizersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.get_authorizers_amazon_api_gateway_authorizers_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAuthorizersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetAuthorizersResponse](aws_api_gateway/models/get_authorizers_response.py), [GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody](aws_api_gateway/errors/get_authorizers_amazon_api_gateway_authorizers_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAuthorizersResponse](aws_api_gateway/models/get_authorizers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAuthorizersAmazonApiGatewayAuthorizersApiErrorBody](aws_api_gateway/errors/get_authorizers_amazon_api_gateway_authorizers_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_invoke_authorizer(rest_api_id: str, authorizer_id: str, *, body: RestapisAuthorizersRequestTestInvokeAuthorizer | RestapisAuthorizersRequestTestInvokeAuthorizerDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TestInvokeAuthorizerResponse, TestInvokeAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Simulate the execution of an Authorizer in your RestApi with headers, parameters, and an incoming request body.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.test_invoke_authorizer("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TestInvokeAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestInvokeAuthorizerErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.test_invoke_authorizer(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TestInvokeAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestInvokeAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>authorizer_id</code> | <code>str</code> | Specifies a test invoke authorizer request's Authorizer ID. |
| <code>body</code> | <code>[RestapisAuthorizersRequestTestInvokeAuthorizer](aws_api_gateway/models/restapis_authorizers_request_test_invoke_authorizer.py) \| [RestapisAuthorizersRequestTestInvokeAuthorizerDict](aws_api_gateway/models/restapis_authorizers_request_test_invoke_authorizer.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[TestInvokeAuthorizerResponse](aws_api_gateway/models/test_invoke_authorizer_response.py), [TestInvokeAuthorizerErrorBody](aws_api_gateway/errors/test_invoke_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TestInvokeAuthorizerResponse](aws_api_gateway/models/test_invoke_authorizer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[TestInvokeAuthorizerErrorBody](aws_api_gateway/errors/test_invoke_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_authorizer(rest_api_id: str, authorizer_id: str, *, body: RestapisAuthorizersRequestUpdateAuthorizer | RestapisAuthorizersRequestUpdateAuthorizerDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Authorizer, UpdateAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing Authorizer resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.update_authorizer("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Authorizer
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAuthorizerErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.update_authorizer(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Authorizer
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>authorizer_id</code> | <code>str</code> | The identifier of the Authorizer resource. |
| <code>body</code> | <code>[RestapisAuthorizersRequestUpdateAuthorizer](aws_api_gateway/models/restapis_authorizers_request_update_authorizer.py) \| [RestapisAuthorizersRequestUpdateAuthorizerDict](aws_api_gateway/models/restapis_authorizers_request_update_authorizer.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Authorizer](aws_api_gateway/models/authorizer.py), [UpdateAuthorizerErrorBody](aws_api_gateway/errors/update_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Authorizer](aws_api_gateway/models/authorizer.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAuthorizerErrorBody](aws_api_gateway/errors/update_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_authorizer_amazon_api_gateway_authorizers_api(api_id: str, authorizer_id: str, *, body: V2ApisAuthorizersRequestUpdateAuthorizer | V2ApisAuthorizersRequestUpdateAuthorizerDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAuthorizerResponse, UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an Authorizer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers_api.with_raw_response.update_authorizer_amazon_api_gateway_authorizers_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody
```

**Async**

```python
result = await async_client.authorizers_api.with_raw_response.update_authorizer_amazon_api_gateway_authorizers_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>authorizer_id</code> | <code>str</code> | The authorizer identifier. |
| <code>body</code> | <code>[V2ApisAuthorizersRequestUpdateAuthorizer](aws_api_gateway/models/v2_apis_authorizers_request_update_authorizer.py) \| [V2ApisAuthorizersRequestUpdateAuthorizerDict](aws_api_gateway/models/v2_apis_authorizers_request_update_authorizer.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateAuthorizerResponse](aws_api_gateway/models/update_authorizer_response.py), [UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody](aws_api_gateway/errors/update_authorizer_amazon_api_gateway_authorizers_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAuthorizerResponse](aws_api_gateway/models/update_authorizer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAuthorizerAmazonApiGatewayAuthorizersApiErrorBody](aws_api_gateway/errors/update_authorizer_amazon_api_gateway_authorizers_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BasePathMappingsApi

> Source: [BasePathMappingsApi](aws_api_gateway/apis/base_path_mappings_api.py)

<details>
<summary><code>def create_base_path_mapping(domain_name: str, *, domain_name_id: str | None = None, body: DomainnamesBasepathmappingsRequest | DomainnamesBasepathmappingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BasePathMapping, CreateBasePathMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new BasePathMapping resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.base_path_mappings_api.with_raw_response.create_base_path_mapping("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BasePathMapping
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBasePathMappingErrorBody
```

**Async**

```python
result = await async_client.base_path_mappings_api.with_raw_response.create_base_path_mapping("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BasePathMapping
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBasePathMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name of the BasePathMapping resource to create. |
| <code>domain_name_id</code> | <code>str \| None</code> | The identifier for the domain name resource. Required for private custom domain names.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[DomainnamesBasepathmappingsRequest](aws_api_gateway/models/domainnames_basepathmappings_request.py) \| [DomainnamesBasepathmappingsRequestDict](aws_api_gateway/models/domainnames_basepathmappings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[BasePathMapping](aws_api_gateway/models/base_path_mapping.py), [CreateBasePathMappingErrorBody](aws_api_gateway/errors/create_base_path_mapping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BasePathMapping](aws_api_gateway/models/base_path_mapping.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateBasePathMappingErrorBody](aws_api_gateway/errors/create_base_path_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_base_path_mapping(domain_name: str, base_path: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteBasePathMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the BasePathMapping resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.base_path_mappings_api.with_raw_response.delete_base_path_mapping(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBasePathMappingErrorBody
```

**Async**

```python
result = await async_client.base_path_mappings_api.with_raw_response.delete_base_path_mapping(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBasePathMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name of the BasePathMapping resource to delete. |
| <code>base_path</code> | <code>str</code> | The base path name of the BasePathMapping resource to delete. To specify an empty base path, set this parameter to '(none)'. |
| <code>domain_name_id</code> | <code>str \| None</code> | The identifier for the domain name resource. Supported only for private custom domain names.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteBasePathMappingErrorBody](aws_api_gateway/errors/delete_base_path_mapping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteBasePathMappingErrorBody](aws_api_gateway/errors/delete_base_path_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_base_path_mapping(domain_name: str, base_path: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BasePathMapping, GetBasePathMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describe a BasePathMapping resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.base_path_mappings_api.with_raw_response.get_base_path_mapping(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BasePathMapping
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBasePathMappingErrorBody
```

**Async**

```python
result = await async_client.base_path_mappings_api.with_raw_response.get_base_path_mapping(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BasePathMapping
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBasePathMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name of the BasePathMapping resource to be described. |
| <code>base_path</code> | <code>str</code> | The base path name that callers of the API must provide as part of the URL after the domain name. This value must be unique for all of the mappings across a single API. Specify '(none)' if you do not want callers to specify any base path name after the domain name. |
| <code>domain_name_id</code> | <code>str \| None</code> | The identifier for the domain name resource. Supported only for private custom domain names.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[BasePathMapping](aws_api_gateway/models/base_path_mapping.py), [GetBasePathMappingErrorBody](aws_api_gateway/errors/get_base_path_mapping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BasePathMapping](aws_api_gateway/models/base_path_mapping.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBasePathMappingErrorBody](aws_api_gateway/errors/get_base_path_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_base_path_mappings(domain_name: str, *, domain_name_id: str | None = None, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BasePathMappings, GetBasePathMappingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents a collection of BasePathMapping resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.base_path_mappings_api.with_raw_response.get_base_path_mappings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BasePathMappings
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBasePathMappingsErrorBody
```

**Async**

```python
result = await async_client.base_path_mappings_api.with_raw_response.get_base_path_mappings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BasePathMappings
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBasePathMappingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name of a BasePathMapping resource. |
| <code>domain_name_id</code> | <code>str \| None</code> | The identifier for the domain name resource. Supported only for private custom domain names.<br>**Default**: <code>None</code> |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[BasePathMappings](aws_api_gateway/models/base_path_mappings.py), [GetBasePathMappingsErrorBody](aws_api_gateway/errors/get_base_path_mappings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BasePathMappings](aws_api_gateway/models/base_path_mappings.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBasePathMappingsErrorBody](aws_api_gateway/errors/get_base_path_mappings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_base_path_mapping(domain_name: str, base_path: str, *, domain_name_id: str | None = None, body: DomainnamesBasepathmappingsRequestUpdateBasePathMapping | DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BasePathMapping, UpdateBasePathMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about the BasePathMapping resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.base_path_mappings_api.with_raw_response.update_base_path_mapping(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BasePathMapping
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBasePathMappingErrorBody
```

**Async**

```python
result = await async_client.base_path_mappings_api.with_raw_response.update_base_path_mapping(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BasePathMapping
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBasePathMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name of the BasePathMapping resource to change. |
| <code>base_path</code> | <code>str</code> | The base path of the BasePathMapping resource to change. To specify an empty base path, set this parameter to '(none)'. |
| <code>domain_name_id</code> | <code>str \| None</code> | The identifier for the domain name resource. Supported only for private custom domain names.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[DomainnamesBasepathmappingsRequestUpdateBasePathMapping](aws_api_gateway/models/domainnames_basepathmappings_request_update_base_path_mapping.py) \| [DomainnamesBasepathmappingsRequestUpdateBasePathMappingDict](aws_api_gateway/models/domainnames_basepathmappings_request_update_base_path_mapping.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[BasePathMapping](aws_api_gateway/models/base_path_mapping.py), [UpdateBasePathMappingErrorBody](aws_api_gateway/errors/update_base_path_mapping_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BasePathMapping](aws_api_gateway/models/base_path_mapping.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateBasePathMappingErrorBody](aws_api_gateway/errors/update_base_path_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Cache

> Source: [Cache](aws_api_gateway/apis/cache.py)

<details>
<summary><code>def flush_stage_authorizers_cache(rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, FlushStageAuthorizersCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Flushes all authorizer cache entries on a stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache.with_raw_response.flush_stage_authorizers_cache("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FlushStageAuthorizersCacheErrorBody
```

**Async**

```python
result = await async_client.cache.with_raw_response.flush_stage_authorizers_cache(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FlushStageAuthorizersCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>stage_name</code> | <code>str</code> | The name of the stage to flush. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [FlushStageAuthorizersCacheErrorBody](aws_api_gateway/errors/flush_stage_authorizers_cache_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[FlushStageAuthorizersCacheErrorBody](aws_api_gateway/errors/flush_stage_authorizers_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def flush_stage_cache(rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, FlushStageCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Flushes a stage's cache.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache.with_raw_response.flush_stage_cache("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FlushStageCacheErrorBody
```

**Async**

```python
result = await async_client.cache.with_raw_response.flush_stage_cache("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FlushStageCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>stage_name</code> | <code>str</code> | The name of the stage to flush its cache. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [FlushStageCacheErrorBody](aws_api_gateway/errors/flush_stage_cache_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[FlushStageCacheErrorBody](aws_api_gateway/errors/flush_stage_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_authorizers_cache(api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, ResetAuthorizersCacheErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resets all authorizer cache entries on a stage. Supported only for HTTP APIs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cache.with_raw_response.reset_authorizers_cache("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetAuthorizersCacheErrorBody
```

**Async**

```python
result = await async_client.cache.with_raw_response.reset_authorizers_cache(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetAuthorizersCacheErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>stage_name</code> | <code>str</code> | The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores, or be $default. Maximum length is 128 characters. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [ResetAuthorizersCacheErrorBody](aws_api_gateway/errors/reset_authorizers_cache_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[ResetAuthorizersCacheErrorBody](aws_api_gateway/errors/reset_authorizers_cache_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ClientcertificatesApi

> Source: [ClientcertificatesApi](aws_api_gateway/apis/clientcertificates_api.py)

<details>
<summary><code>def delete_client_certificate(client_certificate_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteClientCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the ClientCertificate resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clientcertificates_api.with_raw_response.delete_client_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClientCertificateErrorBody
```

**Async**

```python
result = await async_client.clientcertificates_api.with_raw_response.delete_client_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteClientCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>client_certificate_id</code> | <code>str</code> | The identifier of the ClientCertificate resource to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteClientCertificateErrorBody](aws_api_gateway/errors/delete_client_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteClientCertificateErrorBody](aws_api_gateway/errors/delete_client_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_client_certificate(*, body: ClientcertificatesRequestGenerateClientCertificate | ClientcertificatesRequestGenerateClientCertificateDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ClientCertificate, GenerateClientCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a ClientCertificate resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clientcertificates_api.with_raw_response.generate_client_certificate()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientCertificate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateClientCertificateErrorBody
```

**Async**

```python
result = await async_client.clientcertificates_api.with_raw_response.generate_client_certificate()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientCertificate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateClientCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ClientcertificatesRequestGenerateClientCertificate](aws_api_gateway/models/clientcertificates_request_generate_client_certificate.py) \| [ClientcertificatesRequestGenerateClientCertificateDict](aws_api_gateway/models/clientcertificates_request_generate_client_certificate.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ClientCertificate](aws_api_gateway/models/client_certificate.py), [GenerateClientCertificateErrorBody](aws_api_gateway/errors/generate_client_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ClientCertificate](aws_api_gateway/models/client_certificate.py)</code> -- Success

**On `Failure`**: `error` is <code>[GenerateClientCertificateErrorBody](aws_api_gateway/errors/generate_client_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_client_certificate(client_certificate_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ClientCertificate, GetClientCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the current ClientCertificate resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clientcertificates_api.with_raw_response.get_client_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientCertificate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientCertificateErrorBody
```

**Async**

```python
result = await async_client.clientcertificates_api.with_raw_response.get_client_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientCertificate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>client_certificate_id</code> | <code>str</code> | The identifier of the ClientCertificate resource to be described. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ClientCertificate](aws_api_gateway/models/client_certificate.py), [GetClientCertificateErrorBody](aws_api_gateway/errors/get_client_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ClientCertificate](aws_api_gateway/models/client_certificate.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetClientCertificateErrorBody](aws_api_gateway/errors/get_client_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_client_certificates(*, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ClientCertificates, GetClientCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a collection of ClientCertificate resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clientcertificates_api.with_raw_response.get_client_certificates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientCertificates
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientCertificatesErrorBody
```

**Async**

```python
result = await async_client.clientcertificates_api.with_raw_response.get_client_certificates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientCertificates
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ClientCertificates](aws_api_gateway/models/client_certificates.py), [GetClientCertificatesErrorBody](aws_api_gateway/errors/get_client_certificates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ClientCertificates](aws_api_gateway/models/client_certificates.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetClientCertificatesErrorBody](aws_api_gateway/errors/get_client_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_client_certificate(client_certificate_id: str, *, body: ClientcertificatesRequest | ClientcertificatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ClientCertificate, UpdateClientCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about an ClientCertificate resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.clientcertificates_api.with_raw_response.update_client_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientCertificate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClientCertificateErrorBody
```

**Async**

```python
result = await async_client.clientcertificates_api.with_raw_response.update_client_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ClientCertificate
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateClientCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>client_certificate_id</code> | <code>str</code> | The identifier of the ClientCertificate resource to be updated. |
| <code>body</code> | <code>[ClientcertificatesRequest](aws_api_gateway/models/clientcertificates_request.py) \| [ClientcertificatesRequestDict](aws_api_gateway/models/clientcertificates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ClientCertificate](aws_api_gateway/models/client_certificate.py), [UpdateClientCertificateErrorBody](aws_api_gateway/errors/update_client_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ClientCertificate](aws_api_gateway/models/client_certificate.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateClientCertificateErrorBody](aws_api_gateway/errors/update_client_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Connections

> Source: [Connections](aws_api_gateway/apis/connections.py)

<details>
<summary><code>def delete_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete the connection with the provided id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connections.with_raw_response.delete_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.delete_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connection_id</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteConnectionErrorBody](aws_api_gateway/errors/delete_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConnectionErrorBody](aws_api_gateway/errors/delete_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 410, 429 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connection(connection_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConnectionResponse, GetConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get information about the connection with the provided id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connections.with_raw_response.get_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectionErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.get_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connection_id</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetConnectionResponse](aws_api_gateway/models/get_connection_response.py), [GetConnectionErrorBody](aws_api_gateway/errors/get_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConnectionResponse](aws_api_gateway/models/get_connection_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConnectionErrorBody](aws_api_gateway/errors/get_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 410, 429 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_to_connection(connection_id: str, *, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, PostToConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends the provided data to the specified connection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connections.with_raw_response.post_to_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostToConnectionErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.post_to_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostToConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connection_id</code> | <code>str</code> | The identifier of the connection that a specific client is using. |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [PostToConnectionErrorBody](aws_api_gateway/errors/post_to_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[PostToConnectionErrorBody](aws_api_gateway/errors/post_to_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 410, 429 | <code>dict&#91;str, Any&#93;</code> |
| 413 | <code>[PayloadTooLargeException](aws_api_gateway/models/payload_too_large_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DeploymentsApi

> Source: [DeploymentsApi](aws_api_gateway/apis/deployments_api.py)

<details>
<summary><code>def create_deployment(rest_api_id: str, *, body: RestapisDeploymentsRequest | RestapisDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Deployment, CreateDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Deployment resource, which makes a specified RestApi callable over the internet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deployments_api.with_raw_response.create_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Deployment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeploymentErrorBody
```

**Async**

```python
result = await async_client.deployments_api.with_raw_response.create_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Deployment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>body</code> | <code>[RestapisDeploymentsRequest](aws_api_gateway/models/restapis_deployments_request.py) \| [RestapisDeploymentsRequestDict](aws_api_gateway/models/restapis_deployments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Deployment](aws_api_gateway/models/deployment.py), [CreateDeploymentErrorBody](aws_api_gateway/errors/create_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Deployment](aws_api_gateway/models/deployment.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDeploymentErrorBody](aws_api_gateway/errors/create_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](aws_api_gateway/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_deployment_amazon_api_gateway_deployments_api(api_id: str, *, body: V2ApisDeploymentsRequest | V2ApisDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDeploymentResponse, CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Deployment for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deployments_api.with_raw_response.create_deployment_amazon_api_gateway_deployments_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody
```

**Async**

```python
result = await async_client.deployments_api.with_raw_response.create_deployment_amazon_api_gateway_deployments_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>body</code> | <code>[V2ApisDeploymentsRequest](aws_api_gateway/models/v2_apis_deployments_request.py) \| [V2ApisDeploymentsRequestDict](aws_api_gateway/models/v2_apis_deployments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateDeploymentResponse](aws_api_gateway/models/create_deployment_response.py), [CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody](aws_api_gateway/errors/create_deployment_amazon_api_gateway_deployments_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDeploymentResponse](aws_api_gateway/models/create_deployment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDeploymentAmazonApiGatewayDeploymentsApiErrorBody](aws_api_gateway/errors/create_deployment_amazon_api_gateway_deployments_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_deployment(rest_api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Deployment resource. Deleting a deployment will only succeed if there are no Stage resources associated with it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deployments_api.with_raw_response.delete_deployment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeploymentErrorBody
```

**Async**

```python
result = await async_client.deployments_api.with_raw_response.delete_deployment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>deployment_id</code> | <code>str</code> | The identifier of the Deployment resource to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteDeploymentErrorBody](aws_api_gateway/errors/delete_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDeploymentErrorBody](aws_api_gateway/errors/delete_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_deployment_amazon_api_gateway_deployments_api(api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deployments_api.with_raw_response.delete_deployment_amazon_api_gateway_deployments_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody
```

**Async**

```python
result = await async_client.deployments_api.with_raw_response.delete_deployment_amazon_api_gateway_deployments_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>deployment_id</code> | <code>str</code> | The deployment ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody](aws_api_gateway/errors/delete_deployment_amazon_api_gateway_deployments_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDeploymentAmazonApiGatewayDeploymentsApiErrorBody](aws_api_gateway/errors/delete_deployment_amazon_api_gateway_deployments_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment(rest_api_id: str, deployment_id: str, *, embed: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Deployment, GetDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a Deployment resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deployments_api.with_raw_response.get_deployment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Deployment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentErrorBody
```

**Async**

```python
result = await async_client.deployments_api.with_raw_response.get_deployment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Deployment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>deployment_id</code> | <code>str</code> | The identifier of the Deployment resource to get information about. |
| <code>embed</code> | <code>list&#91;str&#93; \| None</code> | A query parameter to retrieve the specified embedded resources of the returned Deployment resource in the response. In a REST API call, this embed parameter value is a list of comma-separated strings, as in GET /restapis/{restapi_id}/deployments/{deployment_id}?embed=var1,var2. The SDK and other platform-dependent libraries might use a different format for the list. Currently, this request supports only retrieval of the embedded API summary this way. Hence, the parameter value must be a single-valued list containing only the "apisummary" string. For example, GET /restapis/{restapi_id}/deployme<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Deployment](aws_api_gateway/models/deployment.py), [GetDeploymentErrorBody](aws_api_gateway/errors/get_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Deployment](aws_api_gateway/models/deployment.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDeploymentErrorBody](aws_api_gateway/errors/get_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](aws_api_gateway/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment_amazon_api_gateway_deployments_api(api_id: str, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDeploymentResponse, GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a Deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deployments_api.with_raw_response.get_deployment_amazon_api_gateway_deployments_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody
```

**Async**

```python
result = await async_client.deployments_api.with_raw_response.get_deployment_amazon_api_gateway_deployments_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>deployment_id</code> | <code>str</code> | The deployment ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetDeploymentResponse](aws_api_gateway/models/get_deployment_response.py), [GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody](aws_api_gateway/errors/get_deployment_amazon_api_gateway_deployments_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDeploymentResponse](aws_api_gateway/models/get_deployment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDeploymentAmazonApiGatewayDeploymentsApiErrorBody](aws_api_gateway/errors/get_deployment_amazon_api_gateway_deployments_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployments(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Deployments, GetDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a Deployments collection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deployments_api.with_raw_response.get_deployments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Deployments
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentsErrorBody
```

**Async**

```python
result = await async_client.deployments_api.with_raw_response.get_deployments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Deployments
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Deployments](aws_api_gateway/models/deployments.py), [GetDeploymentsErrorBody](aws_api_gateway/errors/get_deployments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Deployments](aws_api_gateway/models/deployments.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDeploymentsErrorBody](aws_api_gateway/errors/get_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](aws_api_gateway/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployments_amazon_api_gateway_deployments_api(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDeploymentsResponse, GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the Deployments for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deployments_api.with_raw_response.get_deployments_amazon_api_gateway_deployments_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody
```

**Async**

```python
result = await async_client.deployments_api.with_raw_response.get_deployments_amazon_api_gateway_deployments_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetDeploymentsResponse](aws_api_gateway/models/get_deployments_response.py), [GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody](aws_api_gateway/errors/get_deployments_amazon_api_gateway_deployments_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDeploymentsResponse](aws_api_gateway/models/get_deployments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDeploymentsAmazonApiGatewayDeploymentsApiErrorBody](aws_api_gateway/errors/get_deployments_amazon_api_gateway_deployments_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_deployment(rest_api_id: str, deployment_id: str, *, body: RestapisDeploymentsRequestUpdateDeployment | RestapisDeploymentsRequestUpdateDeploymentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Deployment, UpdateDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about a Deployment resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deployments_api.with_raw_response.update_deployment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Deployment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeploymentErrorBody
```

**Async**

```python
result = await async_client.deployments_api.with_raw_response.update_deployment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Deployment
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>deployment_id</code> | <code>str</code> | The replacement identifier for the Deployment resource to change information about. |
| <code>body</code> | <code>[RestapisDeploymentsRequestUpdateDeployment](aws_api_gateway/models/restapis_deployments_request_update_deployment.py) \| [RestapisDeploymentsRequestUpdateDeploymentDict](aws_api_gateway/models/restapis_deployments_request_update_deployment.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Deployment](aws_api_gateway/models/deployment.py), [UpdateDeploymentErrorBody](aws_api_gateway/errors/update_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Deployment](aws_api_gateway/models/deployment.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDeploymentErrorBody](aws_api_gateway/errors/update_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| 503 | <code>[ServiceUnavailableException](aws_api_gateway/models/service_unavailable_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_deployment_amazon_api_gateway_deployments_api(api_id: str, deployment_id: str, *, body: V2ApisDeploymentsRequestUpdateDeployment | V2ApisDeploymentsRequestUpdateDeploymentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDeploymentResponse, UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a Deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deployments_api.with_raw_response.update_deployment_amazon_api_gateway_deployments_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody
```

**Async**

```python
result = await async_client.deployments_api.with_raw_response.update_deployment_amazon_api_gateway_deployments_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>deployment_id</code> | <code>str</code> | The deployment ID. |
| <code>body</code> | <code>[V2ApisDeploymentsRequestUpdateDeployment](aws_api_gateway/models/v2_apis_deployments_request_update_deployment.py) \| [V2ApisDeploymentsRequestUpdateDeploymentDict](aws_api_gateway/models/v2_apis_deployments_request_update_deployment.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateDeploymentResponse](aws_api_gateway/models/update_deployment_response.py), [UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody](aws_api_gateway/errors/update_deployment_amazon_api_gateway_deployments_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDeploymentResponse](aws_api_gateway/models/update_deployment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDeploymentAmazonApiGatewayDeploymentsApiErrorBody](aws_api_gateway/errors/update_deployment_amazon_api_gateway_deployments_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Documentation

> Source: [Documentation](aws_api_gateway/apis/documentation.py)

<details>
<summary><code>def create_documentation_part(rest_api_id: str, *, body: RestapisDocumentationPartsRequest | RestapisDocumentationPartsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DocumentationPart, CreateDocumentationPartErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a documentation part.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.create_documentation_part("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationPart
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDocumentationPartErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.create_documentation_part("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationPart
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDocumentationPartErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>body</code> | <code>[RestapisDocumentationPartsRequest](aws_api_gateway/models/restapis_documentation_parts_request.py) \| [RestapisDocumentationPartsRequestDict](aws_api_gateway/models/restapis_documentation_parts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DocumentationPart](aws_api_gateway/models/documentation_part.py), [CreateDocumentationPartErrorBody](aws_api_gateway/errors/create_documentation_part_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DocumentationPart](aws_api_gateway/models/documentation_part.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDocumentationPartErrorBody](aws_api_gateway/errors/create_documentation_part_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_documentation_version(rest_api_id: str, *, body: RestapisDocumentationVersionsRequest | RestapisDocumentationVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DocumentationVersion, CreateDocumentationVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a documentation version

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.create_documentation_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationVersion
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDocumentationVersionErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.create_documentation_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationVersion
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDocumentationVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>body</code> | <code>[RestapisDocumentationVersionsRequest](aws_api_gateway/models/restapis_documentation_versions_request.py) \| [RestapisDocumentationVersionsRequestDict](aws_api_gateway/models/restapis_documentation_versions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DocumentationVersion](aws_api_gateway/models/documentation_version.py), [CreateDocumentationVersionErrorBody](aws_api_gateway/errors/create_documentation_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DocumentationVersion](aws_api_gateway/models/documentation_version.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDocumentationVersionErrorBody](aws_api_gateway/errors/create_documentation_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_documentation_part(rest_api_id: str, documentation_part_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDocumentationPartErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a documentation part

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.delete_documentation_part("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDocumentationPartErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.delete_documentation_part(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDocumentationPartErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>documentation_part_id</code> | <code>str</code> | The identifier of the to-be-deleted documentation part. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteDocumentationPartErrorBody](aws_api_gateway/errors/delete_documentation_part_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDocumentationPartErrorBody](aws_api_gateway/errors/delete_documentation_part_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_documentation_version(rest_api_id: str, documentation_version: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDocumentationVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a documentation version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.delete_documentation_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDocumentationVersionErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.delete_documentation_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDocumentationVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>documentation_version</code> | <code>str</code> | The version identifier of a to-be-deleted documentation snapshot. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteDocumentationVersionErrorBody](aws_api_gateway/errors/delete_documentation_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDocumentationVersionErrorBody](aws_api_gateway/errors/delete_documentation_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_documentation_part(rest_api_id: str, documentation_part_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DocumentationPart, GetDocumentationPartErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a documentation part.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.get_documentation_part("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationPart
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDocumentationPartErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.get_documentation_part(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationPart
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDocumentationPartErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>documentation_part_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DocumentationPart](aws_api_gateway/models/documentation_part.py), [GetDocumentationPartErrorBody](aws_api_gateway/errors/get_documentation_part_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DocumentationPart](aws_api_gateway/models/documentation_part.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDocumentationPartErrorBody](aws_api_gateway/errors/get_documentation_part_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_documentation_parts(rest_api_id: str, *, type_: TypeGetDocumentationPartsOrStr | None = None, name: str | None = None, path: str | None = None, position: str | None = None, limit: int | None = None, location_status: LocationStatusOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DocumentationParts, GetDocumentationPartsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets documentation parts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.get_documentation_parts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationParts
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDocumentationPartsErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.get_documentation_parts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationParts
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDocumentationPartsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>type_</code> | <code>[TypeGetDocumentationPartsOrStr](aws_api_gateway/models/enums/type_get_documentation_parts.py) \| None</code> | The type of API entities of the to-be-retrieved documentation parts.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | The name of API entities of the to-be-retrieved documentation parts.<br>**Default**: <code>None</code> |
| <code>path</code> | <code>str \| None</code> | The path of API entities of the to-be-retrieved documentation parts.<br>**Default**: <code>None</code> |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>location_status</code> | <code>[LocationStatusOrStr](aws_api_gateway/models/enums/location_status.py) \| None</code> | The status of the API documentation parts to retrieve. Valid values are DOCUMENTED for retrieving DocumentationPart resources with content and UNDOCUMENTED for DocumentationPart resources without content.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DocumentationParts](aws_api_gateway/models/documentation_parts.py), [GetDocumentationPartsErrorBody](aws_api_gateway/errors/get_documentation_parts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DocumentationParts](aws_api_gateway/models/documentation_parts.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDocumentationPartsErrorBody](aws_api_gateway/errors/get_documentation_parts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_documentation_version(rest_api_id: str, documentation_version: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DocumentationVersion, GetDocumentationVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a documentation version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.get_documentation_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationVersion
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDocumentationVersionErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.get_documentation_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationVersion
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDocumentationVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>documentation_version</code> | <code>str</code> | The version identifier of the to-be-retrieved documentation snapshot. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DocumentationVersion](aws_api_gateway/models/documentation_version.py), [GetDocumentationVersionErrorBody](aws_api_gateway/errors/get_documentation_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DocumentationVersion](aws_api_gateway/models/documentation_version.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDocumentationVersionErrorBody](aws_api_gateway/errors/get_documentation_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_documentation_versions(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DocumentationVersions, GetDocumentationVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets documentation versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.get_documentation_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationVersions
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDocumentationVersionsErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.get_documentation_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationVersions
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDocumentationVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DocumentationVersions](aws_api_gateway/models/documentation_versions.py), [GetDocumentationVersionsErrorBody](aws_api_gateway/errors/get_documentation_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DocumentationVersions](aws_api_gateway/models/documentation_versions.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDocumentationVersionsErrorBody](aws_api_gateway/errors/get_documentation_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_documentation_parts(rest_api_id: str, *, mode: ModeOrStr | None = None, failonwarnings: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DocumentationPartIds, ImportDocumentationPartsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports documentation parts

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.import_documentation_parts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationPartIds
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportDocumentationPartsErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.import_documentation_parts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationPartIds
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportDocumentationPartsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>mode</code> | <code>[ModeOrStr](aws_api_gateway/models/enums/mode.py) \| None</code> | A query parameter to indicate whether to overwrite (overwrite) any existing DocumentationParts definition or to merge (merge) the new definition into the existing one. The default value is merge.<br>**Default**: <code>None</code> |
| <code>failonwarnings</code> | <code>bool \| None</code> | A query parameter to specify whether to rollback the documentation importation (true) or not (false) when a warning is encountered. The default value is false.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DocumentationPartIds](aws_api_gateway/models/documentation_part_ids.py), [ImportDocumentationPartsErrorBody](aws_api_gateway/errors/import_documentation_parts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DocumentationPartIds](aws_api_gateway/models/documentation_part_ids.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportDocumentationPartsErrorBody](aws_api_gateway/errors/import_documentation_parts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_documentation_part(rest_api_id: str, documentation_part_id: str, *, body: RestapisDocumentationPartsRequestUpdateDocumentationPart | RestapisDocumentationPartsRequestUpdateDocumentationPartDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DocumentationPart, UpdateDocumentationPartErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a documentation part.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.update_documentation_part("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationPart
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDocumentationPartErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.update_documentation_part(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationPart
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDocumentationPartErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>documentation_part_id</code> | <code>str</code> | The identifier of the to-be-updated documentation part. |
| <code>body</code> | <code>[RestapisDocumentationPartsRequestUpdateDocumentationPart](aws_api_gateway/models/restapis_documentation_parts_request_update_documentation_part.py) \| [RestapisDocumentationPartsRequestUpdateDocumentationPartDict](aws_api_gateway/models/restapis_documentation_parts_request_update_documentation_part.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DocumentationPart](aws_api_gateway/models/documentation_part.py), [UpdateDocumentationPartErrorBody](aws_api_gateway/errors/update_documentation_part_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DocumentationPart](aws_api_gateway/models/documentation_part.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDocumentationPartErrorBody](aws_api_gateway/errors/update_documentation_part_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_documentation_version(rest_api_id: str, documentation_version: str, *, body: RestapisDocumentationVersionsRequestUpdateDocumentationVersion | RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DocumentationVersion, UpdateDocumentationVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a documentation version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documentation.with_raw_response.update_documentation_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationVersion
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDocumentationVersionErrorBody
```

**Async**

```python
result = await async_client.documentation.with_raw_response.update_documentation_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DocumentationVersion
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDocumentationVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>documentation_version</code> | <code>str</code> | The version identifier of the to-be-updated documentation version. |
| <code>body</code> | <code>[RestapisDocumentationVersionsRequestUpdateDocumentationVersion](aws_api_gateway/models/restapis_documentation_versions_request_update_documentation_version.py) \| [RestapisDocumentationVersionsRequestUpdateDocumentationVersionDict](aws_api_gateway/models/restapis_documentation_versions_request_update_documentation_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DocumentationVersion](aws_api_gateway/models/documentation_version.py), [UpdateDocumentationVersionErrorBody](aws_api_gateway/errors/update_documentation_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DocumentationVersion](aws_api_gateway/models/documentation_version.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDocumentationVersionErrorBody](aws_api_gateway/errors/update_documentation_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DomainNamesApi

> Source: [DomainNamesApi](aws_api_gateway/apis/domain_names_api.py)

<details>
<summary><code>def create_domain_name(*, body: DomainnamesRequest | DomainnamesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DomainName, CreateDomainNameErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new domain name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_names_api.with_raw_response.create_domain_name()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainName
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainNameErrorBody
```

**Async**

```python
result = await async_client.domain_names_api.with_raw_response.create_domain_name()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainName
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainNameErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DomainnamesRequest](aws_api_gateway/models/domainnames_request.py) \| [DomainnamesRequestDict](aws_api_gateway/models/domainnames_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DomainName](aws_api_gateway/models/domain_name.py), [CreateDomainNameErrorBody](aws_api_gateway/errors/create_domain_name_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DomainName](aws_api_gateway/models/domain_name.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomainNameErrorBody](aws_api_gateway/errors/create_domain_name_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_domain_name1(*, body: V2DomainnamesRequest | V2DomainnamesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDomainNameResponse, CreateDomainName1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a domain name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_names_api.with_raw_response.create_domain_name1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainNameResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainName1ErrorBody
```

**Async**

```python
result = await async_client.domain_names_api.with_raw_response.create_domain_name1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainNameResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainName1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V2DomainnamesRequest](aws_api_gateway/models/v2_domainnames_request.py) \| [V2DomainnamesRequestDict](aws_api_gateway/models/v2_domainnames_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateDomainNameResponse](aws_api_gateway/models/create_domain_name_response.py), [CreateDomainName1ErrorBody](aws_api_gateway/errors/create_domain_name1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDomainNameResponse](aws_api_gateway/models/create_domain_name_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomainName1ErrorBody](aws_api_gateway/errors/create_domain_name1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain_name(domain_name: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDomainNameErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the DomainName resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_names_api.with_raw_response.delete_domain_name("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainNameErrorBody
```

**Async**

```python
result = await async_client.domain_names_api.with_raw_response.delete_domain_name("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainNameErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the DomainName resource to be deleted. |
| <code>domain_name_id</code> | <code>str \| None</code> | The identifier for the domain name resource. Supported only for private custom domain names.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteDomainNameErrorBody](aws_api_gateway/errors/delete_domain_name_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainNameErrorBody](aws_api_gateway/errors/delete_domain_name_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain_name_amazon_api_gateway_domain_names_api(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a domain name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_names_api.with_raw_response.delete_domain_name_amazon_api_gateway_domain_names_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody
```

**Async**

```python
result = await async_client.domain_names_api.with_raw_response.delete_domain_name_amazon_api_gateway_domain_names_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody](aws_api_gateway/errors/delete_domain_name_amazon_api_gateway_domain_names_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainNameAmazonApiGatewayDomainNamesApiErrorBody](aws_api_gateway/errors/delete_domain_name_amazon_api_gateway_domain_names_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain_name(domain_name: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DomainName, GetDomainNameErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents a domain name that is contained in a simpler, more intuitive URL that can be called.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_names_api.with_raw_response.get_domain_name("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainName
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainNameErrorBody
```

**Async**

```python
result = await async_client.domain_names_api.with_raw_response.get_domain_name("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainName
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainNameErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the DomainName resource. |
| <code>domain_name_id</code> | <code>str \| None</code> | The identifier for the domain name resource. Required for private custom domain names.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DomainName](aws_api_gateway/models/domain_name.py), [GetDomainNameErrorBody](aws_api_gateway/errors/get_domain_name_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DomainName](aws_api_gateway/models/domain_name.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainNameErrorBody](aws_api_gateway/errors/get_domain_name_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain_name_amazon_api_gateway_domain_names_api(domain_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDomainNameResponse, GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a domain name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_names_api.with_raw_response.get_domain_name_amazon_api_gateway_domain_names_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainNameResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody
```

**Async**

```python
result = await async_client.domain_names_api.with_raw_response.get_domain_name_amazon_api_gateway_domain_names_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainNameResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetDomainNameResponse](aws_api_gateway/models/get_domain_name_response.py), [GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody](aws_api_gateway/errors/get_domain_name_amazon_api_gateway_domain_names_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDomainNameResponse](aws_api_gateway/models/get_domain_name_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainNameAmazonApiGatewayDomainNamesApiErrorBody](aws_api_gateway/errors/get_domain_name_amazon_api_gateway_domain_names_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain_names(*, position: str | None = None, limit: int | None = None, resource_owner: ResourceOwnerOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DomainNames, GetDomainNamesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents a collection of DomainName resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_names_api.with_raw_response.get_domain_names()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainNames
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainNamesErrorBody
```

**Async**

```python
result = await async_client.domain_names_api.with_raw_response.get_domain_names()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainNames
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainNamesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>resource_owner</code> | <code>[ResourceOwnerOrStr](aws_api_gateway/models/enums/resource_owner.py) \| None</code> | The owner of the domain name access association.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DomainNames](aws_api_gateway/models/domain_names.py), [GetDomainNamesErrorBody](aws_api_gateway/errors/get_domain_names_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DomainNames](aws_api_gateway/models/domain_names.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainNamesErrorBody](aws_api_gateway/errors/get_domain_names_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain_names_amazon_api_gateway_domain_names_api(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDomainNamesResponse, GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the domain names for an AWS account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_names_api.with_raw_response.get_domain_names_amazon_api_gateway_domain_names_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainNamesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody
```

**Async**

```python
result = await async_client.domain_names_api.with_raw_response.get_domain_names_amazon_api_gateway_domain_names_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainNamesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetDomainNamesResponse](aws_api_gateway/models/get_domain_names_response.py), [GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody](aws_api_gateway/errors/get_domain_names_amazon_api_gateway_domain_names_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDomainNamesResponse](aws_api_gateway/models/get_domain_names_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainNamesAmazonApiGatewayDomainNamesApiErrorBody](aws_api_gateway/errors/get_domain_names_amazon_api_gateway_domain_names_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_domain_name(domain_name: str, *, domain_name_id: str | None = None, body: DomainnamesRequestUpdateDomainName | DomainnamesRequestUpdateDomainNameDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DomainName, UpdateDomainNameErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about the DomainName resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_names_api.with_raw_response.update_domain_name("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainName
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainNameErrorBody
```

**Async**

```python
result = await async_client.domain_names_api.with_raw_response.update_domain_name("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainName
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainNameErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The name of the DomainName resource to be changed. |
| <code>domain_name_id</code> | <code>str \| None</code> | The identifier for the domain name resource. Supported only for private custom domain names.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[DomainnamesRequestUpdateDomainName](aws_api_gateway/models/domainnames_request_update_domain_name.py) \| [DomainnamesRequestUpdateDomainNameDict](aws_api_gateway/models/domainnames_request_update_domain_name.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DomainName](aws_api_gateway/models/domain_name.py), [UpdateDomainNameErrorBody](aws_api_gateway/errors/update_domain_name_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DomainName](aws_api_gateway/models/domain_name.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDomainNameErrorBody](aws_api_gateway/errors/update_domain_name_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_domain_name_amazon_api_gateway_domain_names_api(domain_name: str, *, body: V2DomainnamesRequestUpdateDomainName | V2DomainnamesRequestUpdateDomainNameDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDomainNameResponse, UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a domain name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_names_api.with_raw_response.update_domain_name_amazon_api_gateway_domain_names_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainNameResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody
```

**Async**

```python
result = await async_client.domain_names_api.with_raw_response.update_domain_name_amazon_api_gateway_domain_names_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainNameResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>body</code> | <code>[V2DomainnamesRequestUpdateDomainName](aws_api_gateway/models/v2_domainnames_request_update_domain_name.py) \| [V2DomainnamesRequestUpdateDomainNameDict](aws_api_gateway/models/v2_domainnames_request_update_domain_name.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateDomainNameResponse](aws_api_gateway/models/update_domain_name_response.py), [UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody](aws_api_gateway/errors/update_domain_name_amazon_api_gateway_domain_names_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDomainNameResponse](aws_api_gateway/models/update_domain_name_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDomainNameAmazonApiGatewayDomainNamesApiErrorBody](aws_api_gateway/errors/update_domain_name_amazon_api_gateway_domain_names_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DomainnameaccessassociationsApi

> Source: [DomainnameaccessassociationsApi](aws_api_gateway/apis/domainnameaccessassociations_api.py)

<details>
<summary><code>def create_domain_name_access_association(*, body: DomainnameaccessassociationsRequest | DomainnameaccessassociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DomainNameAccessAssociation, CreateDomainNameAccessAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a domain name access association resource between an access association source and a private custom domain name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domainnameaccessassociations_api.with_raw_response.create_domain_name_access_association()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainNameAccessAssociation
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainNameAccessAssociationErrorBody
```

**Async**

```python
result = await async_client.domainnameaccessassociations_api.with_raw_response.create_domain_name_access_association()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainNameAccessAssociation
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainNameAccessAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DomainnameaccessassociationsRequest](aws_api_gateway/models/domainnameaccessassociations_request.py) \| [DomainnameaccessassociationsRequestDict](aws_api_gateway/models/domainnameaccessassociations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DomainNameAccessAssociation](aws_api_gateway/models/domain_name_access_association.py), [CreateDomainNameAccessAssociationErrorBody](aws_api_gateway/errors/create_domain_name_access_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DomainNameAccessAssociation](aws_api_gateway/models/domain_name_access_association.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomainNameAccessAssociationErrorBody](aws_api_gateway/errors/create_domain_name_access_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain_name_access_association(domain_name_access_association_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDomainNameAccessAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the DomainNameAccessAssociation resource. Only the AWS account that created the DomainNameAccessAssociation resource can delete it. To stop an access association source in another AWS account from accessing your private custom domain name, use the RejectDomainNameAccessAssociation operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domainnameaccessassociations_api.with_raw_response.delete_domain_name_access_association(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainNameAccessAssociationErrorBody
```

**Async**

```python
result = await async_client.domainnameaccessassociations_api.with_raw_response.delete_domain_name_access_association(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainNameAccessAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name_access_association_arn</code> | <code>str</code> | The ARN of the domain name access association resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteDomainNameAccessAssociationErrorBody](aws_api_gateway/errors/delete_domain_name_access_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainNameAccessAssociationErrorBody](aws_api_gateway/errors/delete_domain_name_access_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain_name_access_associations(*, position: str | None = None, limit: int | None = None, resource_owner: ResourceOwnerOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DomainNameAccessAssociations, GetDomainNameAccessAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents a collection on DomainNameAccessAssociations resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domainnameaccessassociations_api.with_raw_response.get_domain_name_access_associations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainNameAccessAssociations
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainNameAccessAssociationsErrorBody
```

**Async**

```python
result = await async_client.domainnameaccessassociations_api.with_raw_response.get_domain_name_access_associations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DomainNameAccessAssociations
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainNameAccessAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>resource_owner</code> | <code>[ResourceOwnerOrStr](aws_api_gateway/models/enums/resource_owner.py) \| None</code> | The owner of the domain name access association. Use SELF to only list the domain name access associations owned by your own account. Use OTHER_ACCOUNTS to list the domain name access associations with your private custom domain names that are owned by other AWS accounts.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[DomainNameAccessAssociations](aws_api_gateway/models/domain_name_access_associations.py), [GetDomainNameAccessAssociationsErrorBody](aws_api_gateway/errors/get_domain_name_access_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DomainNameAccessAssociations](aws_api_gateway/models/domain_name_access_associations.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainNameAccessAssociationsErrorBody](aws_api_gateway/errors/get_domain_name_access_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GatewayResponsesApi

> Source: [GatewayResponsesApi](aws_api_gateway/apis/gateway_responses_api.py)

<details>
<summary><code>def delete_gateway_response(rest_api_id: str, response_type: ResponseTypeVariantUcpdqjOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteGatewayResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Clears any customization of a GatewayResponse of a specified response type on the given RestApi and resets it with the default settings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_responses_api.with_raw_response.delete_gateway_response(
    "some example string", ResponseTypeVariantUcpdqj.DEFAULT_4_XX
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGatewayResponseErrorBody
```

**Async**

```python
result = await async_client.gateway_responses_api.with_raw_response.delete_gateway_response(
    "some example string", ResponseTypeVariantUcpdqj.DEFAULT_4_XX
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGatewayResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>response_type</code> | <code>[ResponseTypeVariantUcpdqjOrStr](aws_api_gateway/models/enums/response_type_variant_ucpdqj.py)</code> | The response type of the associated GatewayResponse. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteGatewayResponseErrorBody](aws_api_gateway/errors/delete_gateway_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteGatewayResponseErrorBody](aws_api_gateway/errors/delete_gateway_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_gateway_response(rest_api_id: str, response_type: ResponseTypeVariantUcpdqjOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GatewayResponse, GetGatewayResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a GatewayResponse of a specified response type on the given RestApi.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_responses_api.with_raw_response.get_gateway_response(
    "some example string", ResponseTypeVariantUcpdqj.DEFAULT_4_XX
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGatewayResponseErrorBody
```

**Async**

```python
result = await async_client.gateway_responses_api.with_raw_response.get_gateway_response(
    "some example string", ResponseTypeVariantUcpdqj.DEFAULT_4_XX
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGatewayResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>response_type</code> | <code>[ResponseTypeVariantUcpdqjOrStr](aws_api_gateway/models/enums/response_type_variant_ucpdqj.py)</code> | The response type of the associated GatewayResponse. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GatewayResponse](aws_api_gateway/models/gateway_response.py), [GetGatewayResponseErrorBody](aws_api_gateway/errors/get_gateway_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GatewayResponse](aws_api_gateway/models/gateway_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGatewayResponseErrorBody](aws_api_gateway/errors/get_gateway_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_gateway_responses(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GatewayResponses, GetGatewayResponsesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the GatewayResponses collection on the given RestApi. If an API developer has not added any definitions for gateway responses, the result will be the API Gateway-generated default GatewayResponses collection for the supported response types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_responses_api.with_raw_response.get_gateway_responses("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GatewayResponses
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGatewayResponsesErrorBody
```

**Async**

```python
result = await async_client.gateway_responses_api.with_raw_response.get_gateway_responses("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GatewayResponses
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGatewayResponsesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set. The GatewayResponse collection does not support pagination and the position does not apply here.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500. The GatewayResponses collection does not support pagination and the limit does not apply here.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GatewayResponses](aws_api_gateway/models/gateway_responses.py), [GetGatewayResponsesErrorBody](aws_api_gateway/errors/get_gateway_responses_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GatewayResponses](aws_api_gateway/models/gateway_responses.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGatewayResponsesErrorBody](aws_api_gateway/errors/get_gateway_responses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_gateway_response(rest_api_id: str, response_type: ResponseTypeVariantUcpdqjOrStr, *, body: RestapisGatewayresponsesRequest | RestapisGatewayresponsesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GatewayResponse, PutGatewayResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a customization of a GatewayResponse of a specified response type and status code on the given RestApi.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_responses_api.with_raw_response.put_gateway_response(
    "some example string", ResponseTypeVariantUcpdqj.DEFAULT_4_XX
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutGatewayResponseErrorBody
```

**Async**

```python
result = await async_client.gateway_responses_api.with_raw_response.put_gateway_response(
    "some example string", ResponseTypeVariantUcpdqj.DEFAULT_4_XX
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutGatewayResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>response_type</code> | <code>[ResponseTypeVariantUcpdqjOrStr](aws_api_gateway/models/enums/response_type_variant_ucpdqj.py)</code> | The response type of the associated GatewayResponse |
| <code>body</code> | <code>[RestapisGatewayresponsesRequest](aws_api_gateway/models/restapis_gatewayresponses_request.py) \| [RestapisGatewayresponsesRequestDict](aws_api_gateway/models/restapis_gatewayresponses_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GatewayResponse](aws_api_gateway/models/gateway_response.py), [PutGatewayResponseErrorBody](aws_api_gateway/errors/put_gateway_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GatewayResponse](aws_api_gateway/models/gateway_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutGatewayResponseErrorBody](aws_api_gateway/errors/put_gateway_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_gateway_response(rest_api_id: str, response_type: ResponseTypeVariantUcpdqjOrStr, *, body: RestapisGatewayresponsesRequestUpdateGatewayResponse | RestapisGatewayresponsesRequestUpdateGatewayResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GatewayResponse, UpdateGatewayResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a GatewayResponse of a specified response type on the given RestApi.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.gateway_responses_api.with_raw_response.update_gateway_response(
    "some example string", ResponseTypeVariantUcpdqj.DEFAULT_4_XX
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGatewayResponseErrorBody
```

**Async**

```python
result = await async_client.gateway_responses_api.with_raw_response.update_gateway_response(
    "some example string", ResponseTypeVariantUcpdqj.DEFAULT_4_XX
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GatewayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGatewayResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>response_type</code> | <code>[ResponseTypeVariantUcpdqjOrStr](aws_api_gateway/models/enums/response_type_variant_ucpdqj.py)</code> | The response type of the associated GatewayResponse. |
| <code>body</code> | <code>[RestapisGatewayresponsesRequestUpdateGatewayResponse](aws_api_gateway/models/restapis_gatewayresponses_request_update_gateway_response.py) \| [RestapisGatewayresponsesRequestUpdateGatewayResponseDict](aws_api_gateway/models/restapis_gatewayresponses_request_update_gateway_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GatewayResponse](aws_api_gateway/models/gateway_response.py), [UpdateGatewayResponseErrorBody](aws_api_gateway/errors/update_gateway_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GatewayResponse](aws_api_gateway/models/gateway_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateGatewayResponseErrorBody](aws_api_gateway/errors/update_gateway_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Integrationresponses

> Source: [Integrationresponses](aws_api_gateway/apis/integrationresponses.py)

<details>
<summary><code>def create_integration_response(api_id: str, integration_id: str, *, body: V2ApisIntegrationsIntegrationresponsesRequest | V2ApisIntegrationsIntegrationresponsesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateIntegrationResponseResponse, CreateIntegrationResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an IntegrationResponses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrationresponses.with_raw_response.create_integration_response(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIntegrationResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIntegrationResponseErrorBody
```

**Async**

```python
result = await async_client.integrationresponses.with_raw_response.create_integration_response(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIntegrationResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIntegrationResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>integration_id</code> | <code>str</code> | The integration ID. |
| <code>body</code> | <code>[V2ApisIntegrationsIntegrationresponsesRequest](aws_api_gateway/models/v2_apis_integrations_integrationresponses_request.py) \| [V2ApisIntegrationsIntegrationresponsesRequestDict](aws_api_gateway/models/v2_apis_integrations_integrationresponses_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateIntegrationResponseResponse](aws_api_gateway/models/create_integration_response_response.py), [CreateIntegrationResponseErrorBody](aws_api_gateway/errors/create_integration_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateIntegrationResponseResponse](aws_api_gateway/models/create_integration_response_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateIntegrationResponseErrorBody](aws_api_gateway/errors/create_integration_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_integration_response(api_id: str, integration_id: str, integration_response_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteIntegrationResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an IntegrationResponses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrationresponses.with_raw_response.delete_integration_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationResponseErrorBody
```

**Async**

```python
result = await async_client.integrationresponses.with_raw_response.delete_integration_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>integration_id</code> | <code>str</code> | The integration ID. |
| <code>integration_response_id</code> | <code>str</code> | The integration response ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteIntegrationResponseErrorBody](aws_api_gateway/errors/delete_integration_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIntegrationResponseErrorBody](aws_api_gateway/errors/delete_integration_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integration_response(api_id: str, integration_id: str, integration_response_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIntegrationResponseResponse, GetIntegrationResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an IntegrationResponses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrationresponses.with_raw_response.get_integration_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntegrationResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationResponseErrorBody
```

**Async**

```python
result = await async_client.integrationresponses.with_raw_response.get_integration_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntegrationResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>integration_id</code> | <code>str</code> | The integration ID. |
| <code>integration_response_id</code> | <code>str</code> | The integration response ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetIntegrationResponseResponse](aws_api_gateway/models/get_integration_response_response.py), [GetIntegrationResponseErrorBody](aws_api_gateway/errors/get_integration_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIntegrationResponseResponse](aws_api_gateway/models/get_integration_response_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIntegrationResponseErrorBody](aws_api_gateway/errors/get_integration_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integration_responses(api_id: str, integration_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIntegrationResponsesResponse, GetIntegrationResponsesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the IntegrationResponses for an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrationresponses.with_raw_response.get_integration_responses(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntegrationResponsesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationResponsesErrorBody
```

**Async**

```python
result = await async_client.integrationresponses.with_raw_response.get_integration_responses(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntegrationResponsesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationResponsesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>integration_id</code> | <code>str</code> | The integration ID. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetIntegrationResponsesResponse](aws_api_gateway/models/get_integration_responses_response.py), [GetIntegrationResponsesErrorBody](aws_api_gateway/errors/get_integration_responses_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIntegrationResponsesResponse](aws_api_gateway/models/get_integration_responses_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIntegrationResponsesErrorBody](aws_api_gateway/errors/get_integration_responses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_integration_response(api_id: str, integration_id: str, integration_response_id: str, *, body: V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest | V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateIntegrationResponseResponse, UpdateIntegrationResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an IntegrationResponses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrationresponses.with_raw_response.update_integration_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIntegrationResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntegrationResponseErrorBody
```

**Async**

```python
result = await async_client.integrationresponses.with_raw_response.update_integration_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIntegrationResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntegrationResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>integration_id</code> | <code>str</code> | The integration ID. |
| <code>integration_response_id</code> | <code>str</code> | The integration response ID. |
| <code>body</code> | <code>[V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequest](aws_api_gateway/models/v2_apis_integrations_integrationresponses_integration_response_id_request.py) \| [V2ApisIntegrationsIntegrationresponsesIntegrationResponseIdRequestDict](aws_api_gateway/models/v2_apis_integrations_integrationresponses_integration_response_id_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateIntegrationResponseResponse](aws_api_gateway/models/update_integration_response_response.py), [UpdateIntegrationResponseErrorBody](aws_api_gateway/errors/update_integration_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateIntegrationResponseResponse](aws_api_gateway/models/update_integration_response_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIntegrationResponseErrorBody](aws_api_gateway/errors/update_integration_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Integrations

> Source: [Integrations](aws_api_gateway/apis/integrations.py)

<details>
<summary><code>def create_integration(api_id: str, *, body: V2ApisIntegrationsRequest | V2ApisIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateIntegrationResult, CreateIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.create_integration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIntegrationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIntegrationErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.create_integration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIntegrationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>body</code> | <code>[V2ApisIntegrationsRequest](aws_api_gateway/models/v2_apis_integrations_request.py) \| [V2ApisIntegrationsRequestDict](aws_api_gateway/models/v2_apis_integrations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateIntegrationResult](aws_api_gateway/models/create_integration_result.py), [CreateIntegrationErrorBody](aws_api_gateway/errors/create_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateIntegrationResult](aws_api_gateway/models/create_integration_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateIntegrationErrorBody](aws_api_gateway/errors/create_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_integration(rest_api_id: str, resource_id: str, http_method: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents a delete integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.delete_integration(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.delete_integration(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | Specifies a delete integration request's resource identifier. |
| <code>http_method</code> | <code>str</code> | Specifies a delete integration request's HTTP method. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteIntegrationErrorBody](aws_api_gateway/errors/delete_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIntegrationErrorBody](aws_api_gateway/errors/delete_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_integration_response2(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteIntegrationResponse2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents a delete integration response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.delete_integration_response2(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationResponse2ErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.delete_integration_response2(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationResponse2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | Specifies a delete integration response request's resource identifier. |
| <code>http_method</code> | <code>str</code> | Specifies a delete integration response request's HTTP method. |
| <code>status_code</code> | <code>str</code> | Specifies a delete integration response request's status code. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteIntegrationResponse2ErrorBody](aws_api_gateway/errors/delete_integration_response2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIntegrationResponse2ErrorBody](aws_api_gateway/errors/delete_integration_response2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_integration_amazon_api_gateway_integrations_api(api_id: str, integration_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.delete_integration_amazon_api_gateway_integrations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.delete_integration_amazon_api_gateway_integrations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>integration_id</code> | <code>str</code> | The integration ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody](aws_api_gateway/errors/delete_integration_amazon_api_gateway_integrations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIntegrationAmazonApiGatewayIntegrationsApiErrorBody](aws_api_gateway/errors/delete_integration_amazon_api_gateway_integrations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integration(rest_api_id: str, resource_id: str, http_method: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Integration, GetIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the integration settings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.get_integration(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Integration
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.get_integration(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Integration
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | Specifies a get integration request's resource identifier |
| <code>http_method</code> | <code>str</code> | Specifies a get integration request's HTTP method. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Integration](aws_api_gateway/models/integration.py), [GetIntegrationErrorBody](aws_api_gateway/errors/get_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Integration](aws_api_gateway/models/integration.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIntegrationErrorBody](aws_api_gateway/errors/get_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integration_response2(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[IntegrationResponse, GetIntegrationResponse2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents a get integration response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.get_integration_response2(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationResponse2ErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.get_integration_response2(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationResponse2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | Specifies a get integration response request's resource identifier. |
| <code>http_method</code> | <code>str</code> | Specifies a get integration response request's HTTP method. |
| <code>status_code</code> | <code>str</code> | Specifies a get integration response request's status code. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[IntegrationResponse](aws_api_gateway/models/integration_response.py), [GetIntegrationResponse2ErrorBody](aws_api_gateway/errors/get_integration_response2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[IntegrationResponse](aws_api_gateway/models/integration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIntegrationResponse2ErrorBody](aws_api_gateway/errors/get_integration_response2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integration_amazon_api_gateway_integrations_api(api_id: str, integration_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIntegrationResult, GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.get_integration_amazon_api_gateway_integrations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntegrationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.get_integration_amazon_api_gateway_integrations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntegrationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>integration_id</code> | <code>str</code> | The integration ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetIntegrationResult](aws_api_gateway/models/get_integration_result.py), [GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody](aws_api_gateway/errors/get_integration_amazon_api_gateway_integrations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIntegrationResult](aws_api_gateway/models/get_integration_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIntegrationAmazonApiGatewayIntegrationsApiErrorBody](aws_api_gateway/errors/get_integration_amazon_api_gateway_integrations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_integrations(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIntegrationsResponse, GetIntegrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the Integrations for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.get_integrations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationsErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.get_integrations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIntegrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetIntegrationsResponse](aws_api_gateway/models/get_integrations_response.py), [GetIntegrationsErrorBody](aws_api_gateway/errors/get_integrations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIntegrationsResponse](aws_api_gateway/models/get_integrations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIntegrationsErrorBody](aws_api_gateway/errors/get_integrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_integration(rest_api_id: str, resource_id: str, http_method: str, *, body: RestapisResourcesMethodsHttpMethodIntegrationRequest | RestapisResourcesMethodsHttpMethodIntegrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Integration, PutIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets up a method's integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.put_integration(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Integration
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIntegrationErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.put_integration(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Integration
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | Specifies a put integration request's resource ID. |
| <code>http_method</code> | <code>str</code> | Specifies the HTTP method for the integration. |
| <code>body</code> | <code>[RestapisResourcesMethodsHttpMethodIntegrationRequest](aws_api_gateway/models/restapis_resources_methods_http_method_integration_request.py) \| [RestapisResourcesMethodsHttpMethodIntegrationRequestDict](aws_api_gateway/models/restapis_resources_methods_http_method_integration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Integration](aws_api_gateway/models/integration.py), [PutIntegrationErrorBody](aws_api_gateway/errors/put_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Integration](aws_api_gateway/models/integration.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutIntegrationErrorBody](aws_api_gateway/errors/put_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_integration_response(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, body: RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[IntegrationResponse, PutIntegrationResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents a put integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.put_integration_response(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIntegrationResponseErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.put_integration_response(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutIntegrationResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | Specifies a put integration response request's resource identifier. |
| <code>http_method</code> | <code>str</code> | Specifies a put integration response request's HTTP method. |
| <code>status_code</code> | <code>str</code> | Specifies the status code that is used to map the integration response to an existing MethodResponse. |
| <code>body</code> | <code>[RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequest](aws_api_gateway/models/restapis_resources_methods_http_method_integration_responses_status_code_request.py) \| [RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestDict](aws_api_gateway/models/restapis_resources_methods_http_method_integration_responses_status_code_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[IntegrationResponse](aws_api_gateway/models/integration_response.py), [PutIntegrationResponseErrorBody](aws_api_gateway/errors/put_integration_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[IntegrationResponse](aws_api_gateway/models/integration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutIntegrationResponseErrorBody](aws_api_gateway/errors/put_integration_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_integration(rest_api_id: str, resource_id: str, http_method: str, *, body: RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration | RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Integration, UpdateIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents an update integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.update_integration(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Integration
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntegrationErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.update_integration(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Integration
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | Represents an update integration request's resource identifier. |
| <code>http_method</code> | <code>str</code> | Represents an update integration request's HTTP method. |
| <code>body</code> | <code>[RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegration](aws_api_gateway/models/restapis_resources_methods_http_method_integration_request_update_integration.py) \| [RestapisResourcesMethodsHttpMethodIntegrationRequestUpdateIntegrationDict](aws_api_gateway/models/restapis_resources_methods_http_method_integration_request_update_integration.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Integration](aws_api_gateway/models/integration.py), [UpdateIntegrationErrorBody](aws_api_gateway/errors/update_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Integration](aws_api_gateway/models/integration.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIntegrationErrorBody](aws_api_gateway/errors/update_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_integration_response2(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, body: RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd | RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[IntegrationResponse, UpdateIntegrationResponse2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents an update integration response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.update_integration_response2(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntegrationResponse2ErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.update_integration_response2(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type IntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntegrationResponse2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | Specifies an update integration response request's resource identifier. |
| <code>http_method</code> | <code>str</code> | Specifies an update integration response request's HTTP method. |
| <code>status_code</code> | <code>str</code> | Specifies an update integration response request's status code. |
| <code>body</code> | <code>[RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihd](aws_api_gateway/models/restapis_resources_methods_http_method_integration_responses_status_code_request_variant_sxpihd.py) \| [RestapisResourcesMethodsHttpMethodIntegrationResponsesStatusCodeRequestVariantSxpihdDict](aws_api_gateway/models/restapis_resources_methods_http_method_integration_responses_status_code_request_variant_sxpihd.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[IntegrationResponse](aws_api_gateway/models/integration_response.py), [UpdateIntegrationResponse2ErrorBody](aws_api_gateway/errors/update_integration_response2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[IntegrationResponse](aws_api_gateway/models/integration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIntegrationResponse2ErrorBody](aws_api_gateway/errors/update_integration_response2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_integration_amazon_api_gateway_integrations_api(api_id: str, integration_id: str, *, body: V2ApisIntegrationsRequestUpdateIntegration | V2ApisIntegrationsRequestUpdateIntegrationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateIntegrationResult, UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an Integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.integrations.with_raw_response.update_integration_amazon_api_gateway_integrations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIntegrationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody
```

**Async**

```python
result = await async_client.integrations.with_raw_response.update_integration_amazon_api_gateway_integrations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIntegrationResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>integration_id</code> | <code>str</code> | The integration ID. |
| <code>body</code> | <code>[V2ApisIntegrationsRequestUpdateIntegration](aws_api_gateway/models/v2_apis_integrations_request_update_integration.py) \| [V2ApisIntegrationsRequestUpdateIntegrationDict](aws_api_gateway/models/v2_apis_integrations_request_update_integration.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateIntegrationResult](aws_api_gateway/models/update_integration_result.py), [UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody](aws_api_gateway/errors/update_integration_amazon_api_gateway_integrations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateIntegrationResult](aws_api_gateway/models/update_integration_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIntegrationAmazonApiGatewayIntegrationsApiErrorBody](aws_api_gateway/errors/update_integration_amazon_api_gateway_integrations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Keys

> Source: [Keys](aws_api_gateway/apis/keys.py)

<details>
<summary><code>def create_usage_plan_key(usage_plan_id: str, *, body: UsageplansKeysRequest | UsageplansKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UsagePlanKey, CreateUsagePlanKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a usage plan key for adding an existing API key to a usage plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.create_usage_plan_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlanKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUsagePlanKeyErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.create_usage_plan_key("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlanKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUsagePlanKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>usage_plan_id</code> | <code>str</code> | The Id of the UsagePlan resource representing the usage plan containing the to-be-created UsagePlanKey resource representing a plan customer. |
| <code>body</code> | <code>[UsageplansKeysRequest](aws_api_gateway/models/usageplans_keys_request.py) \| [UsageplansKeysRequestDict](aws_api_gateway/models/usageplans_keys_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UsagePlanKey](aws_api_gateway/models/usage_plan_key.py), [CreateUsagePlanKeyErrorBody](aws_api_gateway/errors/create_usage_plan_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UsagePlanKey](aws_api_gateway/models/usage_plan_key.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateUsagePlanKeyErrorBody](aws_api_gateway/errors/create_usage_plan_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_usage_plan_key(usage_plan_id: str, key_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteUsagePlanKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a usage plan key and remove the underlying API key from the associated usage plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.delete_usage_plan_key("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUsagePlanKeyErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.delete_usage_plan_key("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUsagePlanKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>usage_plan_id</code> | <code>str</code> | The Id of the UsagePlan resource representing the usage plan containing the to-be-deleted UsagePlanKey resource representing a plan customer. |
| <code>key_id</code> | <code>str</code> | The Id of the UsagePlanKey resource to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteUsagePlanKeyErrorBody](aws_api_gateway/errors/delete_usage_plan_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteUsagePlanKeyErrorBody](aws_api_gateway/errors/delete_usage_plan_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_usage_plan_key(usage_plan_id: str, key_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UsagePlanKey, GetUsagePlanKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a usage plan key of a given key identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.get_usage_plan_key("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlanKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsagePlanKeyErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.get_usage_plan_key("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlanKey
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsagePlanKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>usage_plan_id</code> | <code>str</code> | The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved UsagePlanKey resource representing a plan customer. |
| <code>key_id</code> | <code>str</code> | The key Id of the to-be-retrieved UsagePlanKey resource representing a plan customer. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UsagePlanKey](aws_api_gateway/models/usage_plan_key.py), [GetUsagePlanKeyErrorBody](aws_api_gateway/errors/get_usage_plan_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UsagePlanKey](aws_api_gateway/models/usage_plan_key.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUsagePlanKeyErrorBody](aws_api_gateway/errors/get_usage_plan_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_usage_plan_keys(usage_plan_id: str, *, position: str | None = None, limit: int | None = None, name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UsagePlanKeys, GetUsagePlanKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all the usage plan keys representing the API keys added to a specified usage plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys.with_raw_response.get_usage_plan_keys("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlanKeys
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsagePlanKeysErrorBody
```

**Async**

```python
result = await async_client.keys.with_raw_response.get_usage_plan_keys("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlanKeys
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsagePlanKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>usage_plan_id</code> | <code>str</code> | The Id of the UsagePlan resource representing the usage plan containing the to-be-retrieved UsagePlanKey resource representing a plan customer. |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | A query parameter specifying the name of the to-be-returned usage plan keys.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UsagePlanKeys](aws_api_gateway/models/usage_plan_keys.py), [GetUsagePlanKeysErrorBody](aws_api_gateway/errors/get_usage_plan_keys_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UsagePlanKeys](aws_api_gateway/models/usage_plan_keys.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUsagePlanKeysErrorBody](aws_api_gateway/errors/get_usage_plan_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Methods

> Source: [Methods](aws_api_gateway/apis/methods.py)

<details>
<summary><code>def delete_method(rest_api_id: str, resource_id: str, http_method: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteMethodErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing Method resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.methods.with_raw_response.delete_method(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMethodErrorBody
```

**Async**

```python
result = await async_client.methods.with_raw_response.delete_method(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMethodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The Resource identifier for the Method resource. |
| <code>http_method</code> | <code>str</code> | The HTTP verb of the Method resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteMethodErrorBody](aws_api_gateway/errors/delete_method_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMethodErrorBody](aws_api_gateway/errors/delete_method_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_method(rest_api_id: str, resource_id: str, http_method: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Method, GetMethodErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describe an existing Method resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.methods.with_raw_response.get_method(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Method
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMethodErrorBody
```

**Async**

```python
result = await async_client.methods.with_raw_response.get_method(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Method
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMethodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The Resource identifier for the Method resource. |
| <code>http_method</code> | <code>str</code> | Specifies the method request's HTTP method type. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Method](aws_api_gateway/models/method.py), [GetMethodErrorBody](aws_api_gateway/errors/get_method_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Method](aws_api_gateway/models/method.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMethodErrorBody](aws_api_gateway/errors/get_method_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_method(rest_api_id: str, resource_id: str, http_method: str, *, body: RestapisResourcesMethodsHttpMethodRequest | RestapisResourcesMethodsHttpMethodRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Method, PutMethodErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a method to an existing Resource resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.methods.with_raw_response.put_method(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Method
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMethodErrorBody
```

**Async**

```python
result = await async_client.methods.with_raw_response.put_method(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Method
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMethodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The Resource identifier for the new Method resource. |
| <code>http_method</code> | <code>str</code> | Specifies the method request's HTTP method type. |
| <code>body</code> | <code>[RestapisResourcesMethodsHttpMethodRequest](aws_api_gateway/models/restapis_resources_methods_http_method_request.py) \| [RestapisResourcesMethodsHttpMethodRequestDict](aws_api_gateway/models/restapis_resources_methods_http_method_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Method](aws_api_gateway/models/method.py), [PutMethodErrorBody](aws_api_gateway/errors/put_method_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Method](aws_api_gateway/models/method.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutMethodErrorBody](aws_api_gateway/errors/put_method_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_invoke_method(rest_api_id: str, resource_id: str, http_method: str, *, body: RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod | RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TestInvokeMethodResponse, TestInvokeMethodErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Simulate the invocation of a Method in your RestApi with headers, parameters, and an incoming request body.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.methods.with_raw_response.test_invoke_method(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TestInvokeMethodResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestInvokeMethodErrorBody
```

**Async**

```python
result = await async_client.methods.with_raw_response.test_invoke_method(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TestInvokeMethodResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestInvokeMethodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | Specifies a test invoke method request's resource ID. |
| <code>http_method</code> | <code>str</code> | Specifies a test invoke method request's HTTP method. |
| <code>body</code> | <code>[RestapisResourcesMethodsHttpMethodRequestTestInvokeMethod](aws_api_gateway/models/restapis_resources_methods_http_method_request_test_invoke_method.py) \| [RestapisResourcesMethodsHttpMethodRequestTestInvokeMethodDict](aws_api_gateway/models/restapis_resources_methods_http_method_request_test_invoke_method.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[TestInvokeMethodResponse](aws_api_gateway/models/test_invoke_method_response.py), [TestInvokeMethodErrorBody](aws_api_gateway/errors/test_invoke_method_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TestInvokeMethodResponse](aws_api_gateway/models/test_invoke_method_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[TestInvokeMethodErrorBody](aws_api_gateway/errors/test_invoke_method_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_method(rest_api_id: str, resource_id: str, http_method: str, *, body: RestapisResourcesMethodsHttpMethodRequestUpdateMethod | RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Method, UpdateMethodErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing Method resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.methods.with_raw_response.update_method(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Method
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMethodErrorBody
```

**Async**

```python
result = await async_client.methods.with_raw_response.update_method(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Method
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMethodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The Resource identifier for the Method resource. |
| <code>http_method</code> | <code>str</code> | The HTTP verb of the Method resource. |
| <code>body</code> | <code>[RestapisResourcesMethodsHttpMethodRequestUpdateMethod](aws_api_gateway/models/restapis_resources_methods_http_method_request_update_method.py) \| [RestapisResourcesMethodsHttpMethodRequestUpdateMethodDict](aws_api_gateway/models/restapis_resources_methods_http_method_request_update_method.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Method](aws_api_gateway/models/method.py), [UpdateMethodErrorBody](aws_api_gateway/errors/update_method_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Method](aws_api_gateway/models/method.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMethodErrorBody](aws_api_gateway/errors/update_method_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ModelsApi

> Source: [ModelsApi](aws_api_gateway/apis/models_api.py)

<details>
<summary><code>def create_model(rest_api_id: str, *, body: RestapisModelsRequest | RestapisModelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Model, CreateModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a new Model resource to an existing RestApi resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.create_model("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Model
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateModelErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.create_model("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Model
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The RestApi identifier under which the Model will be created. |
| <code>body</code> | <code>[RestapisModelsRequest](aws_api_gateway/models/restapis_models_request.py) \| [RestapisModelsRequestDict](aws_api_gateway/models/restapis_models_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Model](aws_api_gateway/models/model.py), [CreateModelErrorBody](aws_api_gateway/errors/create_model_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Model](aws_api_gateway/models/model.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateModelErrorBody](aws_api_gateway/errors/create_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_model_amazon_api_gateway_models_api(api_id: str, *, body: V2ApisModelsRequest | V2ApisModelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateModelResponse, CreateModelAmazonApiGatewayModelsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Model for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.create_model_amazon_api_gateway_models_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateModelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateModelAmazonApiGatewayModelsApiErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.create_model_amazon_api_gateway_models_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateModelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateModelAmazonApiGatewayModelsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>body</code> | <code>[V2ApisModelsRequest](aws_api_gateway/models/v2_apis_models_request.py) \| [V2ApisModelsRequestDict](aws_api_gateway/models/v2_apis_models_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateModelResponse](aws_api_gateway/models/create_model_response.py), [CreateModelAmazonApiGatewayModelsApiErrorBody](aws_api_gateway/errors/create_model_amazon_api_gateway_models_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateModelResponse](aws_api_gateway/models/create_model_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateModelAmazonApiGatewayModelsApiErrorBody](aws_api_gateway/errors/create_model_amazon_api_gateway_models_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_model(rest_api_id: str, model_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.delete_model("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteModelErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.delete_model("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>model_name</code> | <code>str</code> | The name of the model to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteModelErrorBody](aws_api_gateway/errors/delete_model_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteModelErrorBody](aws_api_gateway/errors/delete_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_model_amazon_api_gateway_models_api(api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteModelAmazonApiGatewayModelsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.delete_model_amazon_api_gateway_models_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteModelAmazonApiGatewayModelsApiErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.delete_model_amazon_api_gateway_models_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteModelAmazonApiGatewayModelsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>model_id</code> | <code>str</code> | The model ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteModelAmazonApiGatewayModelsApiErrorBody](aws_api_gateway/errors/delete_model_amazon_api_gateway_models_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteModelAmazonApiGatewayModelsApiErrorBody](aws_api_gateway/errors/delete_model_amazon_api_gateway_models_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_model(rest_api_id: str, model_name: str, *, flatten: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Model, GetModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes an existing model defined for a RestApi resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.get_model("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Model
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.get_model("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Model
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The RestApi identifier under which the Model exists. |
| <code>model_name</code> | <code>str</code> | The name of the model as an identifier. |
| <code>flatten</code> | <code>bool \| None</code> | A query parameter of a Boolean value to resolve (true) all external model references and returns a flattened model schema or not (false) The default is false.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Model](aws_api_gateway/models/model.py), [GetModelErrorBody](aws_api_gateway/errors/get_model_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Model](aws_api_gateway/models/model.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetModelErrorBody](aws_api_gateway/errors/get_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_model_amazon_api_gateway_models_api(api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetModelResponse, GetModelAmazonApiGatewayModelsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a Model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.get_model_amazon_api_gateway_models_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetModelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelAmazonApiGatewayModelsApiErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.get_model_amazon_api_gateway_models_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetModelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelAmazonApiGatewayModelsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>model_id</code> | <code>str</code> | The model ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetModelResponse](aws_api_gateway/models/get_model_response.py), [GetModelAmazonApiGatewayModelsApiErrorBody](aws_api_gateway/errors/get_model_amazon_api_gateway_models_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetModelResponse](aws_api_gateway/models/get_model_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetModelAmazonApiGatewayModelsApiErrorBody](aws_api_gateway/errors/get_model_amazon_api_gateway_models_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_models(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ModelsModel, GetModelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes existing Models defined for a RestApi resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.get_models("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ModelsModel
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelsErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.get_models("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ModelsModel
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ModelsModel](aws_api_gateway/models/models_model.py), [GetModelsErrorBody](aws_api_gateway/errors/get_models_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ModelsModel](aws_api_gateway/models/models_model.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetModelsErrorBody](aws_api_gateway/errors/get_models_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_models_amazon_api_gateway_models_api(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetModelsResponse, GetModelsAmazonApiGatewayModelsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the Models for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.get_models_amazon_api_gateway_models_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetModelsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelsAmazonApiGatewayModelsApiErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.get_models_amazon_api_gateway_models_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetModelsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelsAmazonApiGatewayModelsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetModelsResponse](aws_api_gateway/models/get_models_response.py), [GetModelsAmazonApiGatewayModelsApiErrorBody](aws_api_gateway/errors/get_models_amazon_api_gateway_models_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetModelsResponse](aws_api_gateway/models/get_models_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetModelsAmazonApiGatewayModelsApiErrorBody](aws_api_gateway/errors/get_models_amazon_api_gateway_models_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_model(rest_api_id: str, model_name: str, *, body: RestapisModelsRequestUpdateModel | RestapisModelsRequestUpdateModelDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Model, UpdateModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about a model. The maximum size of the model is 400 KB.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.update_model("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Model
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateModelErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.update_model("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Model
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>model_name</code> | <code>str</code> | The name of the model to update. |
| <code>body</code> | <code>[RestapisModelsRequestUpdateModel](aws_api_gateway/models/restapis_models_request_update_model.py) \| [RestapisModelsRequestUpdateModelDict](aws_api_gateway/models/restapis_models_request_update_model.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Model](aws_api_gateway/models/model.py), [UpdateModelErrorBody](aws_api_gateway/errors/update_model_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Model](aws_api_gateway/models/model.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateModelErrorBody](aws_api_gateway/errors/update_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_model_amazon_api_gateway_models_api(api_id: str, model_id: str, *, body: V2ApisModelsRequestUpdateModel | V2ApisModelsRequestUpdateModelDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateModelResponse, UpdateModelAmazonApiGatewayModelsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a Model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.update_model_amazon_api_gateway_models_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateModelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateModelAmazonApiGatewayModelsApiErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.update_model_amazon_api_gateway_models_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateModelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateModelAmazonApiGatewayModelsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>model_id</code> | <code>str</code> | The model ID. |
| <code>body</code> | <code>[V2ApisModelsRequestUpdateModel](aws_api_gateway/models/v2_apis_models_request_update_model.py) \| [V2ApisModelsRequestUpdateModelDict](aws_api_gateway/models/v2_apis_models_request_update_model.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateModelResponse](aws_api_gateway/models/update_model_response.py), [UpdateModelAmazonApiGatewayModelsApiErrorBody](aws_api_gateway/errors/update_model_amazon_api_gateway_models_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateModelResponse](aws_api_gateway/models/update_model_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateModelAmazonApiGatewayModelsApiErrorBody](aws_api_gateway/errors/update_model_amazon_api_gateway_models_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](aws_api_gateway/apis/operations.py)

<details>
<summary><code>def delete_access_log_settings(api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteAccessLogSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the AccessLogSettings for a Stage. To disable access logging for a Stage, delete its AccessLogSettings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_access_log_settings("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessLogSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_access_log_settings(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessLogSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>stage_name</code> | <code>str</code> | The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteAccessLogSettingsErrorBody](aws_api_gateway/errors/delete_access_log_settings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAccessLogSettingsErrorBody](aws_api_gateway/errors/delete_access_log_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cors_configuration(api_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteCorsConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a CORS configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_cors_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCorsConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_cors_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCorsConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteCorsConfigurationErrorBody](aws_api_gateway/errors/delete_cors_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCorsConfigurationErrorBody](aws_api_gateway/errors/delete_cors_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_route_request_parameter(api_id: str, request_parameter_key: str, route_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRouteRequestParameterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a route request parameter. Supported only for WebSocket APIs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_route_request_parameter(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteRequestParameterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_route_request_parameter(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteRequestParameterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>request_parameter_key</code> | <code>str</code> | The route request parameter key. |
| <code>route_id</code> | <code>str</code> | The route ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteRouteRequestParameterErrorBody](aws_api_gateway/errors/delete_route_request_parameter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRouteRequestParameterErrorBody](aws_api_gateway/errors/delete_route_request_parameter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_route_settings(api_id: str, route_key: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRouteSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the RouteSettings for a stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_route_settings(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_route_settings(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>route_key</code> | <code>str</code> | The route key. |
| <code>stage_name</code> | <code>str</code> | The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteRouteSettingsErrorBody](aws_api_gateway/errors/delete_route_settings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRouteSettingsErrorBody](aws_api_gateway/errors/delete_route_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_portal(portal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DisablePortalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the publication of a portal portal.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disable_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisablePortalErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disable_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisablePortalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_id</code> | <code>str</code> | The portal identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DisablePortalErrorBody](aws_api_gateway/errors/disable_portal_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DisablePortalErrorBody](aws_api_gateway/errors/disable_portal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def export_api(api_id: str, specification: str, output_type: str, *, export_version: str | None = None, include_extensions: bool | None = None, stage_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ExportApiResponse, ExportApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.export_api(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExportApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.export_api(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExportApiResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExportApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>specification</code> | <code>str</code> | The version of the API specification to use. OAS30, for OpenAPI 3.0, is the only supported value. |
| <code>output_type</code> | <code>str</code> | The output type of the exported definition file. Valid values are JSON and YAML. |
| <code>export_version</code> | <code>str \| None</code> | The version of the API Gateway export algorithm. API Gateway uses the latest version by default. Currently, the only supported version is 1.0.<br>**Default**: <code>None</code> |
| <code>include_extensions</code> | <code>bool \| None</code> | Specifies whether to include API Gateway extensions in the exported API definition. API Gateway extensions are included by default.<br>**Default**: <code>None</code> |
| <code>stage_name</code> | <code>str \| None</code> | The name of the API stage to export. If you don't specify this property, a representation of the latest API configuration is exported.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ExportApiResponse](aws_api_gateway/models/export_api_response.py), [ExportApiErrorBody](aws_api_gateway/errors/export_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ExportApiResponse](aws_api_gateway/models/export_api_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ExportApiErrorBody](aws_api_gateway/errors/export_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Account, GetAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the current Account resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Account](aws_api_gateway/models/account.py), [GetAccountErrorBody](aws_api_gateway/errors/get_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Account](aws_api_gateway/models/account.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAccountErrorBody](aws_api_gateway/errors/get_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_export(rest_api_id: str, stage_name: str, export_type: str, *, accept: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ExportResponse, GetExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports a deployed version of a RestApi in a specified format.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_export(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_export(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>stage_name</code> | <code>str</code> | The name of the Stage that will be exported. |
| <code>export_type</code> | <code>str</code> | The type of export. Acceptable values are 'oas30' for OpenAPI 3.0.x and 'swagger' for Swagger/OpenAPI 2.0. |
| <code>accept</code> | <code>str \| None</code> | The content-type of the export, for example application/json. Currently application/json and application/yaml are supported for exportType ofoas30 and swagger. This should be specified in the Accept header for direct API requests.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ExportResponse](aws_api_gateway/models/export_response.py), [GetExportErrorBody](aws_api_gateway/errors/get_export_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ExportResponse](aws_api_gateway/models/export_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetExportErrorBody](aws_api_gateway/errors/get_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_model_template(rest_api_id: str, model_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Template, GetModelTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a sample mapping template that can be used to transform a payload into the structure of a model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_model_template("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelTemplateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_model_template(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Template
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>model_name</code> | <code>str</code> | The name of the model for which to generate a template. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Template](aws_api_gateway/models/template.py), [GetModelTemplateErrorBody](aws_api_gateway/errors/get_model_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Template](aws_api_gateway/models/template.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetModelTemplateErrorBody](aws_api_gateway/errors/get_model_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_model_template_amazon_api_gateway_operations_api(api_id: str, model_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetModelTemplateResponse, GetModelTemplateAmazonApiGatewayOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a model template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_model_template_amazon_api_gateway_operations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetModelTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelTemplateAmazonApiGatewayOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_model_template_amazon_api_gateway_operations_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetModelTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelTemplateAmazonApiGatewayOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>model_id</code> | <code>str</code> | The model ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetModelTemplateResponse](aws_api_gateway/models/get_model_template_response.py), [GetModelTemplateAmazonApiGatewayOperationsApiErrorBody](aws_api_gateway/errors/get_model_template_amazon_api_gateway_operations_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetModelTemplateResponse](aws_api_gateway/models/get_model_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetModelTemplateAmazonApiGatewayOperationsApiErrorBody](aws_api_gateway/errors/get_model_template_amazon_api_gateway_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sdk(rest_api_id: str, stage_name: str, sdk_type: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SdkResponse, GetSdkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a client SDK for a RestApi and Stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_sdk(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SdkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSdkErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_sdk(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SdkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSdkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>stage_name</code> | <code>str</code> | The name of the Stage that the SDK will use. |
| <code>sdk_type</code> | <code>str</code> | The language for the generated SDK. Currently java, javascript, android, objectivec (for iOS), swift (for iOS), and ruby are supported. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[SdkResponse](aws_api_gateway/models/sdk_response.py), [GetSdkErrorBody](aws_api_gateway/errors/get_sdk_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SdkResponse](aws_api_gateway/models/sdk_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSdkErrorBody](aws_api_gateway/errors/get_sdk_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sdk_type(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SdkType, GetSdkTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an SDK type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_sdk_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SdkType
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSdkTypeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_sdk_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SdkType
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSdkTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The identifier of the queried SdkType instance. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[SdkType](aws_api_gateway/models/sdk_type.py), [GetSdkTypeErrorBody](aws_api_gateway/errors/get_sdk_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SdkType](aws_api_gateway/models/sdk_type.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSdkTypeErrorBody](aws_api_gateway/errors/get_sdk_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sdk_types(*, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SdkTypes, GetSdkTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets SDK types

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_sdk_types()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SdkTypes
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSdkTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_sdk_types()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SdkTypes
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSdkTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[SdkTypes](aws_api_gateway/models/sdk_types.py), [GetSdkTypesErrorBody](aws_api_gateway/errors/get_sdk_types_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SdkTypes](aws_api_gateway/models/sdk_types.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSdkTypesErrorBody](aws_api_gateway/errors/get_sdk_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_usage(usage_plan_id: str, start_date: str, end_date: str, *, key_id: str | None = None, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Usage, GetUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the usage data of a usage plan in a specified time interval.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_usage(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Usage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_usage(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Usage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>usage_plan_id</code> | <code>str</code> | The Id of the usage plan associated with the usage data. |
| <code>start_date</code> | <code>str</code> | The starting date (e.g., 2016-01-01) of the usage data. |
| <code>end_date</code> | <code>str</code> | The ending date (e.g., 2016-12-31) of the usage data. |
| <code>key_id</code> | <code>str \| None</code> | The Id of the API key associated with the resultant usage data.<br>**Default**: <code>None</code> |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Usage](aws_api_gateway/models/usage.py), [GetUsageErrorBody](aws_api_gateway/errors/get_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Usage](aws_api_gateway/models/usage.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUsageErrorBody](aws_api_gateway/errors/get_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def preview_portal(portal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PreviewPortalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a portal preview.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.preview_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PreviewPortalErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.preview_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PreviewPortalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_id</code> | <code>str</code> | The portal identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;dict&#91;str, Any&#93;, [PreviewPortalErrorBody](aws_api_gateway/errors/preview_portal_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PreviewPortalErrorBody](aws_api_gateway/errors/preview_portal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def publish_portal(portal_id: str, *, body: V2PortalsPublishRequest | V2PortalsPublishRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PublishPortalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Publishes a portal.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.publish_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishPortalErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.publish_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PublishPortalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_id</code> | <code>str</code> | The portal identifier. |
| <code>body</code> | <code>[V2PortalsPublishRequest](aws_api_gateway/models/v2_portals_publish_request.py) \| [V2PortalsPublishRequestDict](aws_api_gateway/models/v2_portals_publish_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;dict&#91;str, Any&#93;, [PublishPortalErrorBody](aws_api_gateway/errors/publish_portal_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PublishPortalErrorBody](aws_api_gateway/errors/publish_portal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_domain_name_access_association(domain_name_access_association_arn: str, domain_name_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RejectDomainNameAccessAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rejects a domain name access association with a private custom domain name. To reject a domain name access association with an access association source in another AWS account, use this operation. To remove a domain name access association with an access association source in your own account, use the DeleteDomainNameAccessAssociation operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reject_domain_name_access_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectDomainNameAccessAssociationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reject_domain_name_access_association(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectDomainNameAccessAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name_access_association_arn</code> | <code>str</code> | The ARN of the domain name access association resource. |
| <code>domain_name_arn</code> | <code>str</code> | The ARN of the domain name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [RejectDomainNameAccessAssociationErrorBody](aws_api_gateway/errors/reject_domain_name_access_association_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[RejectDomainNameAccessAssociationErrorBody](aws_api_gateway/errors/reject_domain_name_access_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_account(*, body: AccountRequest | AccountRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Account, UpdateAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about the current Account resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountRequest](aws_api_gateway/models/account_request.py) \| [AccountRequestDict](aws_api_gateway/models/account_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Account](aws_api_gateway/models/account.py), [UpdateAccountErrorBody](aws_api_gateway/errors/update_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Account](aws_api_gateway/models/account.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAccountErrorBody](aws_api_gateway/errors/update_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_usage(usage_plan_id: str, key_id: str, *, body: UsageplansKeysUsageRequest | UsageplansKeysUsageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Usage, UpdateUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Grants a temporary extension to the remaining quota of a usage plan associated with a specified API key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_usage("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Usage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUsageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_usage("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Usage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>usage_plan_id</code> | <code>str</code> | The Id of the usage plan associated with the usage data. |
| <code>key_id</code> | <code>str</code> | The identifier of the API key associated with the usage plan in which a temporary extension is granted to the remaining quota. |
| <code>body</code> | <code>[UsageplansKeysUsageRequest](aws_api_gateway/models/usageplans_keys_usage_request.py) \| [UsageplansKeysUsageRequestDict](aws_api_gateway/models/usageplans_keys_usage_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Usage](aws_api_gateway/models/usage.py), [UpdateUsageErrorBody](aws_api_gateway/errors/update_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Usage](aws_api_gateway/models/usage.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateUsageErrorBody](aws_api_gateway/errors/update_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Portalproducts

> Source: [Portalproducts](aws_api_gateway/apis/portalproducts.py)

<details>
<summary><code>def create_portal_product(*, body: V2PortalproductsRequest | V2PortalproductsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePortalProductResponse, CreatePortalProductErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.portalproducts.with_raw_response.create_portal_product()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePortalProductResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePortalProductErrorBody
```

**Async**

```python
result = await async_client.portalproducts.with_raw_response.create_portal_product()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePortalProductResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePortalProductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V2PortalproductsRequest](aws_api_gateway/models/v2_portalproducts_request.py) \| [V2PortalproductsRequestDict](aws_api_gateway/models/v2_portalproducts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreatePortalProductResponse](aws_api_gateway/models/create_portal_product_response.py), [CreatePortalProductErrorBody](aws_api_gateway/errors/create_portal_product_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePortalProductResponse](aws_api_gateway/models/create_portal_product_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePortalProductErrorBody](aws_api_gateway/errors/create_portal_product_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_portal_product(portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeletePortalProductErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.portalproducts.with_raw_response.delete_portal_product("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePortalProductErrorBody
```

**Async**

```python
result = await async_client.portalproducts.with_raw_response.delete_portal_product("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePortalProductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeletePortalProductErrorBody](aws_api_gateway/errors/delete_portal_product_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeletePortalProductErrorBody](aws_api_gateway/errors/delete_portal_product_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_portal_product(portal_product_id: str, *, resource_owner_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPortalProductResponse, GetPortalProductErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.portalproducts.with_raw_response.get_portal_product("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPortalProductResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPortalProductErrorBody
```

**Async**

```python
result = await async_client.portalproducts.with_raw_response.get_portal_product("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPortalProductResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPortalProductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>resource_owner_account_id</code> | <code>str \| None</code> | The account ID of the resource owner of the portal product.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetPortalProductResponse](aws_api_gateway/models/get_portal_product_response.py), [GetPortalProductErrorBody](aws_api_gateway/errors/get_portal_product_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPortalProductResponse](aws_api_gateway/models/get_portal_product_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPortalProductErrorBody](aws_api_gateway/errors/get_portal_product_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_portal_products(*, max_results: str | None = None, next_token: str | None = None, resource_owner: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPortalProductsResponse, ListPortalProductsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists portal products.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.portalproducts.with_raw_response.list_portal_products()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPortalProductsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPortalProductsErrorBody
```

**Async**

```python
result = await async_client.portalproducts.with_raw_response.list_portal_products()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPortalProductsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPortalProductsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>resource_owner</code> | <code>str \| None</code> | The resource owner of the portal product.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ListPortalProductsResponse](aws_api_gateway/models/list_portal_products_response.py), [ListPortalProductsErrorBody](aws_api_gateway/errors/list_portal_products_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPortalProductsResponse](aws_api_gateway/models/list_portal_products_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPortalProductsErrorBody](aws_api_gateway/errors/list_portal_products_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_portal_product(portal_product_id: str, *, body: V2PortalproductsRequestUpdatePortalProduct | V2PortalproductsRequestUpdatePortalProductDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePortalProductResponse, UpdatePortalProductErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.portalproducts.with_raw_response.update_portal_product("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePortalProductResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePortalProductErrorBody
```

**Async**

```python
result = await async_client.portalproducts.with_raw_response.update_portal_product("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePortalProductResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePortalProductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>body</code> | <code>[V2PortalproductsRequestUpdatePortalProduct](aws_api_gateway/models/v2_portalproducts_request_update_portal_product.py) \| [V2PortalproductsRequestUpdatePortalProductDict](aws_api_gateway/models/v2_portalproducts_request_update_portal_product.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdatePortalProductResponse](aws_api_gateway/models/update_portal_product_response.py), [UpdatePortalProductErrorBody](aws_api_gateway/errors/update_portal_product_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePortalProductResponse](aws_api_gateway/models/update_portal_product_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePortalProductErrorBody](aws_api_gateway/errors/update_portal_product_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Portals

> Source: [Portals](aws_api_gateway/apis/portals.py)

<details>
<summary><code>def create_portal(*, body: V2PortalsRequest | V2PortalsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePortalResponse, CreatePortalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a portal.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.portals.with_raw_response.create_portal()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePortalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePortalErrorBody
```

**Async**

```python
result = await async_client.portals.with_raw_response.create_portal()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePortalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePortalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V2PortalsRequest](aws_api_gateway/models/v2_portals_request.py) \| [V2PortalsRequestDict](aws_api_gateway/models/v2_portals_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreatePortalResponse](aws_api_gateway/models/create_portal_response.py), [CreatePortalErrorBody](aws_api_gateway/errors/create_portal_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePortalResponse](aws_api_gateway/models/create_portal_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePortalErrorBody](aws_api_gateway/errors/create_portal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_portal(portal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeletePortalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a portal.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.portals.with_raw_response.delete_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePortalErrorBody
```

**Async**

```python
result = await async_client.portals.with_raw_response.delete_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePortalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_id</code> | <code>str</code> | The portal identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeletePortalErrorBody](aws_api_gateway/errors/delete_portal_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeletePortalErrorBody](aws_api_gateway/errors/delete_portal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_portal(portal_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPortalResponse, GetPortalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a portal.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.portals.with_raw_response.get_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPortalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPortalErrorBody
```

**Async**

```python
result = await async_client.portals.with_raw_response.get_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPortalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPortalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_id</code> | <code>str</code> | The portal identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetPortalResponse](aws_api_gateway/models/get_portal_response.py), [GetPortalErrorBody](aws_api_gateway/errors/get_portal_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPortalResponse](aws_api_gateway/models/get_portal_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPortalErrorBody](aws_api_gateway/errors/get_portal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_portals(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPortalsResponse, ListPortalsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists portals.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.portals.with_raw_response.list_portals()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPortalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPortalsErrorBody
```

**Async**

```python
result = await async_client.portals.with_raw_response.list_portals()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPortalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPortalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ListPortalsResponse](aws_api_gateway/models/list_portals_response.py), [ListPortalsErrorBody](aws_api_gateway/errors/list_portals_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPortalsResponse](aws_api_gateway/models/list_portals_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPortalsErrorBody](aws_api_gateway/errors/list_portals_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_portal(portal_id: str, *, body: V2PortalsRequestUpdatePortal | V2PortalsRequestUpdatePortalDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePortalResponse, UpdatePortalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a portal.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.portals.with_raw_response.update_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePortalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePortalErrorBody
```

**Async**

```python
result = await async_client.portals.with_raw_response.update_portal("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePortalResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePortalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_id</code> | <code>str</code> | The portal identifier. |
| <code>body</code> | <code>[V2PortalsRequestUpdatePortal](aws_api_gateway/models/v2_portals_request_update_portal.py) \| [V2PortalsRequestUpdatePortalDict](aws_api_gateway/models/v2_portals_request_update_portal.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdatePortalResponse](aws_api_gateway/models/update_portal_response.py), [UpdatePortalErrorBody](aws_api_gateway/errors/update_portal_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePortalResponse](aws_api_gateway/models/update_portal_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePortalErrorBody](aws_api_gateway/errors/update_portal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Productpages

> Source: [Productpages](aws_api_gateway/apis/productpages.py)

<details>
<summary><code>def create_product_page(portal_product_id: str, *, body: V2PortalproductsProductpagesRequest | V2PortalproductsProductpagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateProductPageResponse, CreateProductPageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new product page for a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.productpages.with_raw_response.create_product_page("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProductPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProductPageErrorBody
```

**Async**

```python
result = await async_client.productpages.with_raw_response.create_product_page("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProductPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProductPageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>body</code> | <code>[V2PortalproductsProductpagesRequest](aws_api_gateway/models/v2_portalproducts_productpages_request.py) \| [V2PortalproductsProductpagesRequestDict](aws_api_gateway/models/v2_portalproducts_productpages_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateProductPageResponse](aws_api_gateway/models/create_product_page_response.py), [CreateProductPageErrorBody](aws_api_gateway/errors/create_product_page_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateProductPageResponse](aws_api_gateway/models/create_product_page_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProductPageErrorBody](aws_api_gateway/errors/create_product_page_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_product_page(portal_product_id: str, product_page_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteProductPageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a product page of a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.productpages.with_raw_response.delete_product_page("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProductPageErrorBody
```

**Async**

```python
result = await async_client.productpages.with_raw_response.delete_product_page(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProductPageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>product_page_id</code> | <code>str</code> | The portal product identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteProductPageErrorBody](aws_api_gateway/errors/delete_product_page_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteProductPageErrorBody](aws_api_gateway/errors/delete_product_page_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_product_page(portal_product_id: str, product_page_id: str, *, resource_owner_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetProductPageResponse, GetProductPageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a product page of a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.productpages.with_raw_response.get_product_page("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProductPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProductPageErrorBody
```

**Async**

```python
result = await async_client.productpages.with_raw_response.get_product_page(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProductPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProductPageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>product_page_id</code> | <code>str</code> | The portal product identifier. |
| <code>resource_owner_account_id</code> | <code>str \| None</code> | The account ID of the resource owner of the portal product.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetProductPageResponse](aws_api_gateway/models/get_product_page_response.py), [GetProductPageErrorBody](aws_api_gateway/errors/get_product_page_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetProductPageResponse](aws_api_gateway/models/get_product_page_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetProductPageErrorBody](aws_api_gateway/errors/get_product_page_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_product_pages(portal_product_id: str, *, max_results: str | None = None, next_token: str | None = None, resource_owner_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProductPagesResponse, ListProductPagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the product pages for a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.productpages.with_raw_response.list_product_pages("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProductPagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProductPagesErrorBody
```

**Async**

```python
result = await async_client.productpages.with_raw_response.list_product_pages("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProductPagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProductPagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>resource_owner_account_id</code> | <code>str \| None</code> | The account ID of the resource owner of the portal product.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ListProductPagesResponse](aws_api_gateway/models/list_product_pages_response.py), [ListProductPagesErrorBody](aws_api_gateway/errors/list_product_pages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProductPagesResponse](aws_api_gateway/models/list_product_pages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProductPagesErrorBody](aws_api_gateway/errors/list_product_pages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_product_page(portal_product_id: str, product_page_id: str, *, body: V2PortalproductsProductpagesRequestUpdateProductPage | V2PortalproductsProductpagesRequestUpdateProductPageDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateProductPageResponse, UpdateProductPageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a product page of a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.productpages.with_raw_response.update_product_page("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProductPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProductPageErrorBody
```

**Async**

```python
result = await async_client.productpages.with_raw_response.update_product_page(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProductPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProductPageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>product_page_id</code> | <code>str</code> | The portal product identifier. |
| <code>body</code> | <code>[V2PortalproductsProductpagesRequestUpdateProductPage](aws_api_gateway/models/v2_portalproducts_productpages_request_update_product_page.py) \| [V2PortalproductsProductpagesRequestUpdateProductPageDict](aws_api_gateway/models/v2_portalproducts_productpages_request_update_product_page.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateProductPageResponse](aws_api_gateway/models/update_product_page_response.py), [UpdateProductPageErrorBody](aws_api_gateway/errors/update_product_page_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateProductPageResponse](aws_api_gateway/models/update_product_page_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateProductPageErrorBody](aws_api_gateway/errors/update_product_page_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Productrestendpointpages

> Source: [Productrestendpointpages](aws_api_gateway/apis/productrestendpointpages.py)

<details>
<summary><code>def create_product_rest_endpoint_page(portal_product_id: str, *, body: V2PortalproductsProductrestendpointpagesRequest | V2PortalproductsProductrestendpointpagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateProductRestEndpointPageResponse, CreateProductRestEndpointPageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a product REST endpoint page for a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.productrestendpointpages.with_raw_response.create_product_rest_endpoint_page("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProductRestEndpointPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProductRestEndpointPageErrorBody
```

**Async**

```python
result = await async_client.productrestendpointpages.with_raw_response.create_product_rest_endpoint_page(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProductRestEndpointPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProductRestEndpointPageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>body</code> | <code>[V2PortalproductsProductrestendpointpagesRequest](aws_api_gateway/models/v2_portalproducts_productrestendpointpages_request.py) \| [V2PortalproductsProductrestendpointpagesRequestDict](aws_api_gateway/models/v2_portalproducts_productrestendpointpages_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateProductRestEndpointPageResponse](aws_api_gateway/models/create_product_rest_endpoint_page_response.py), [CreateProductRestEndpointPageErrorBody](aws_api_gateway/errors/create_product_rest_endpoint_page_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateProductRestEndpointPageResponse](aws_api_gateway/models/create_product_rest_endpoint_page_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProductRestEndpointPageErrorBody](aws_api_gateway/errors/create_product_rest_endpoint_page_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_product_rest_endpoint_page(portal_product_id: str, product_rest_endpoint_page_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteProductRestEndpointPageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a product REST endpoint page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.productrestendpointpages.with_raw_response.delete_product_rest_endpoint_page(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProductRestEndpointPageErrorBody
```

**Async**

```python
result = await async_client.productrestendpointpages.with_raw_response.delete_product_rest_endpoint_page(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProductRestEndpointPageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>product_rest_endpoint_page_id</code> | <code>str</code> | The product REST endpoint identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteProductRestEndpointPageErrorBody](aws_api_gateway/errors/delete_product_rest_endpoint_page_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteProductRestEndpointPageErrorBody](aws_api_gateway/errors/delete_product_rest_endpoint_page_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_product_rest_endpoint_page(portal_product_id: str, product_rest_endpoint_page_id: str, *, include_raw_display_content: str | None = None, resource_owner_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetProductRestEndpointPageResponse, GetProductRestEndpointPageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a product REST endpoint page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.productrestendpointpages.with_raw_response.get_product_rest_endpoint_page(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProductRestEndpointPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProductRestEndpointPageErrorBody
```

**Async**

```python
result = await async_client.productrestendpointpages.with_raw_response.get_product_rest_endpoint_page(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProductRestEndpointPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProductRestEndpointPageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>product_rest_endpoint_page_id</code> | <code>str</code> | The product REST endpoint identifier. |
| <code>include_raw_display_content</code> | <code>str \| None</code> | The query parameter to include raw display content.<br>**Default**: <code>None</code> |
| <code>resource_owner_account_id</code> | <code>str \| None</code> | The account ID of the resource owner of the portal product.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetProductRestEndpointPageResponse](aws_api_gateway/models/get_product_rest_endpoint_page_response.py), [GetProductRestEndpointPageErrorBody](aws_api_gateway/errors/get_product_rest_endpoint_page_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetProductRestEndpointPageResponse](aws_api_gateway/models/get_product_rest_endpoint_page_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetProductRestEndpointPageErrorBody](aws_api_gateway/errors/get_product_rest_endpoint_page_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_product_rest_endpoint_pages(portal_product_id: str, *, max_results: str | None = None, next_token: str | None = None, resource_owner_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProductRestEndpointPagesResponse, ListProductRestEndpointPagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the product REST endpoint pages of a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.productrestendpointpages.with_raw_response.list_product_rest_endpoint_pages("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProductRestEndpointPagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProductRestEndpointPagesErrorBody
```

**Async**

```python
result = await async_client.productrestendpointpages.with_raw_response.list_product_rest_endpoint_pages(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProductRestEndpointPagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProductRestEndpointPagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>resource_owner_account_id</code> | <code>str \| None</code> | The account ID of the resource owner of the portal product.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ListProductRestEndpointPagesResponse](aws_api_gateway/models/list_product_rest_endpoint_pages_response.py), [ListProductRestEndpointPagesErrorBody](aws_api_gateway/errors/list_product_rest_endpoint_pages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProductRestEndpointPagesResponse](aws_api_gateway/models/list_product_rest_endpoint_pages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProductRestEndpointPagesErrorBody](aws_api_gateway/errors/list_product_rest_endpoint_pages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_product_rest_endpoint_page(portal_product_id: str, product_rest_endpoint_page_id: str, *, body: V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage | V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateProductRestEndpointPageResponse, UpdateProductRestEndpointPageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a product REST endpoint page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.productrestendpointpages.with_raw_response.update_product_rest_endpoint_page(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProductRestEndpointPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProductRestEndpointPageErrorBody
```

**Async**

```python
result = await async_client.productrestendpointpages.with_raw_response.update_product_rest_endpoint_page(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProductRestEndpointPageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProductRestEndpointPageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>product_rest_endpoint_page_id</code> | <code>str</code> | The product REST endpoint identifier. |
| <code>body</code> | <code>[V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPage](aws_api_gateway/models/v2_portalproducts_productrestendpointpages_request_update_product_rest_endpoint_page.py) \| [V2PortalproductsProductrestendpointpagesRequestUpdateProductRestEndpointPageDict](aws_api_gateway/models/v2_portalproducts_productrestendpointpages_request_update_product_rest_endpoint_page.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateProductRestEndpointPageResponse](aws_api_gateway/models/update_product_rest_endpoint_page_response.py), [UpdateProductRestEndpointPageErrorBody](aws_api_gateway/errors/update_product_rest_endpoint_page_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateProductRestEndpointPageResponse](aws_api_gateway/models/update_product_rest_endpoint_page_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateProductRestEndpointPageErrorBody](aws_api_gateway/errors/update_product_rest_endpoint_page_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RequestValidatorsApi

> Source: [RequestValidatorsApi](aws_api_gateway/apis/request_validators_api.py)

<details>
<summary><code>def create_request_validator(rest_api_id: str, *, body: RestapisRequestvalidatorsRequest | RestapisRequestvalidatorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RequestValidator, CreateRequestValidatorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a RequestValidator of a given RestApi.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.request_validators_api.with_raw_response.create_request_validator("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RequestValidator
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRequestValidatorErrorBody
```

**Async**

```python
result = await async_client.request_validators_api.with_raw_response.create_request_validator("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RequestValidator
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRequestValidatorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>body</code> | <code>[RestapisRequestvalidatorsRequest](aws_api_gateway/models/restapis_requestvalidators_request.py) \| [RestapisRequestvalidatorsRequestDict](aws_api_gateway/models/restapis_requestvalidators_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[RequestValidator](aws_api_gateway/models/request_validator.py), [CreateRequestValidatorErrorBody](aws_api_gateway/errors/create_request_validator_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RequestValidator](aws_api_gateway/models/request_validator.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRequestValidatorErrorBody](aws_api_gateway/errors/create_request_validator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_request_validator(rest_api_id: str, request_validator_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRequestValidatorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a RequestValidator of a given RestApi.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.request_validators_api.with_raw_response.delete_request_validator(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRequestValidatorErrorBody
```

**Async**

```python
result = await async_client.request_validators_api.with_raw_response.delete_request_validator(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRequestValidatorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>request_validator_id</code> | <code>str</code> | The identifier of the RequestValidator to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteRequestValidatorErrorBody](aws_api_gateway/errors/delete_request_validator_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRequestValidatorErrorBody](aws_api_gateway/errors/delete_request_validator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_request_validator(rest_api_id: str, request_validator_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RequestValidator, GetRequestValidatorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a RequestValidator of a given RestApi.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.request_validators_api.with_raw_response.get_request_validator(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RequestValidator
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRequestValidatorErrorBody
```

**Async**

```python
result = await async_client.request_validators_api.with_raw_response.get_request_validator(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RequestValidator
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRequestValidatorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>request_validator_id</code> | <code>str</code> | The identifier of the RequestValidator to be retrieved. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[RequestValidator](aws_api_gateway/models/request_validator.py), [GetRequestValidatorErrorBody](aws_api_gateway/errors/get_request_validator_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RequestValidator](aws_api_gateway/models/request_validator.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRequestValidatorErrorBody](aws_api_gateway/errors/get_request_validator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_request_validators(rest_api_id: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RequestValidators, GetRequestValidatorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the RequestValidators collection of a given RestApi.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.request_validators_api.with_raw_response.get_request_validators("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RequestValidators
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRequestValidatorsErrorBody
```

**Async**

```python
result = await async_client.request_validators_api.with_raw_response.get_request_validators("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RequestValidators
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRequestValidatorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[RequestValidators](aws_api_gateway/models/request_validators.py), [GetRequestValidatorsErrorBody](aws_api_gateway/errors/get_request_validators_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RequestValidators](aws_api_gateway/models/request_validators.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRequestValidatorsErrorBody](aws_api_gateway/errors/get_request_validators_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_request_validator(rest_api_id: str, request_validator_id: str, *, body: RestapisRequestvalidatorsRequestUpdateRequestValidator | RestapisRequestvalidatorsRequestUpdateRequestValidatorDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RequestValidator, UpdateRequestValidatorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a RequestValidator of a given RestApi.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.request_validators_api.with_raw_response.update_request_validator(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RequestValidator
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRequestValidatorErrorBody
```

**Async**

```python
result = await async_client.request_validators_api.with_raw_response.update_request_validator(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RequestValidator
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRequestValidatorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>request_validator_id</code> | <code>str</code> | The identifier of RequestValidator to be updated. |
| <code>body</code> | <code>[RestapisRequestvalidatorsRequestUpdateRequestValidator](aws_api_gateway/models/restapis_requestvalidators_request_update_request_validator.py) \| [RestapisRequestvalidatorsRequestUpdateRequestValidatorDict](aws_api_gateway/models/restapis_requestvalidators_request_update_request_validator.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[RequestValidator](aws_api_gateway/models/request_validator.py), [UpdateRequestValidatorErrorBody](aws_api_gateway/errors/update_request_validator_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RequestValidator](aws_api_gateway/models/request_validator.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRequestValidatorErrorBody](aws_api_gateway/errors/update_request_validator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResourcesApi

> Source: [ResourcesApi](aws_api_gateway/apis/resources_api.py)

<details>
<summary><code>def create_resource(rest_api_id: str, parent_id: str, *, body: RestapisResourcesRequest | RestapisResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Resource, CreateResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Resource resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources_api.with_raw_response.create_resource("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Resource
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceErrorBody
```

**Async**

```python
result = await async_client.resources_api.with_raw_response.create_resource(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Resource
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>parent_id</code> | <code>str</code> | The parent resource's identifier. |
| <code>body</code> | <code>[RestapisResourcesRequest](aws_api_gateway/models/restapis_resources_request.py) \| [RestapisResourcesRequestDict](aws_api_gateway/models/restapis_resources_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Resource](aws_api_gateway/models/resource.py), [CreateResourceErrorBody](aws_api_gateway/errors/create_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Resource](aws_api_gateway/models/resource.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateResourceErrorBody](aws_api_gateway/errors/create_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resource(rest_api_id: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Resource resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources_api.with_raw_response.delete_resource("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceErrorBody
```

**Async**

```python
result = await async_client.resources_api.with_raw_response.delete_resource(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The identifier of the Resource resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteResourceErrorBody](aws_api_gateway/errors/delete_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteResourceErrorBody](aws_api_gateway/errors/delete_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource(rest_api_id: str, resource_id: str, *, embed: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Resource, GetResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources_api.with_raw_response.get_resource("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Resource
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceErrorBody
```

**Async**

```python
result = await async_client.resources_api.with_raw_response.get_resource("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Resource
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The identifier for the Resource resource. |
| <code>embed</code> | <code>list&#91;str&#93; \| None</code> | A query parameter to retrieve the specified resources embedded in the returned Resource representation in the response. This embed parameter value is a list of comma-separated strings. Currently, the request supports only retrieval of the embedded Method resources this way. The query parameter value must be a single-valued list and contain the "methods" string. For example, GET /restapis/{restapi_id}/resources/{resource_id}?embed=methods.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Resource](aws_api_gateway/models/resource.py), [GetResourceErrorBody](aws_api_gateway/errors/get_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Resource](aws_api_gateway/models/resource.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetResourceErrorBody](aws_api_gateway/errors/get_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resources(rest_api_id: str, *, position: str | None = None, limit: int | None = None, embed: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Resources, GetResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about a collection of Resource resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources_api.with_raw_response.get_resources("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Resources
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcesErrorBody
```

**Async**

```python
result = await async_client.resources_api.with_raw_response.get_resources("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Resources
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>embed</code> | <code>list&#91;str&#93; \| None</code> | A query parameter used to retrieve the specified resources embedded in the returned Resources resource in the response. This embed parameter value is a list of comma-separated strings. Currently, the request supports only retrieval of the embedded Method resources this way. The query parameter value must be a single-valued list and contain the "methods" string. For example, GET /restapis/{restapi_id}/resources?embed=methods.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Resources](aws_api_gateway/models/resources.py), [GetResourcesErrorBody](aws_api_gateway/errors/get_resources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Resources](aws_api_gateway/models/resources.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetResourcesErrorBody](aws_api_gateway/errors/get_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_resource(rest_api_id: str, resource_id: str, *, body: RestapisResourcesRequestUpdateResource | RestapisResourcesRequestUpdateResourceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Resource, UpdateResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about a Resource resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resources_api.with_raw_response.update_resource("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Resource
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceErrorBody
```

**Async**

```python
result = await async_client.resources_api.with_raw_response.update_resource(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Resource
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The identifier of the Resource resource. |
| <code>body</code> | <code>[RestapisResourcesRequestUpdateResource](aws_api_gateway/models/restapis_resources_request_update_resource.py) \| [RestapisResourcesRequestUpdateResourceDict](aws_api_gateway/models/restapis_resources_request_update_resource.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Resource](aws_api_gateway/models/resource.py), [UpdateResourceErrorBody](aws_api_gateway/errors/update_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Resource](aws_api_gateway/models/resource.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateResourceErrorBody](aws_api_gateway/errors/update_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Responses

> Source: [Responses](aws_api_gateway/apis/responses.py)

<details>
<summary><code>def delete_method_response(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteMethodResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing MethodResponse resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.responses.with_raw_response.delete_method_response(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMethodResponseErrorBody
```

**Async**

```python
result = await async_client.responses.with_raw_response.delete_method_response(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMethodResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The Resource identifier for the MethodResponse resource. |
| <code>http_method</code> | <code>str</code> | The HTTP verb of the Method resource. |
| <code>status_code</code> | <code>str</code> | The status code identifier for the MethodResponse resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteMethodResponseErrorBody](aws_api_gateway/errors/delete_method_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMethodResponseErrorBody](aws_api_gateway/errors/delete_method_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_method_response(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MethodResponse, GetMethodResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a MethodResponse resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.responses.with_raw_response.get_method_response(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MethodResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMethodResponseErrorBody
```

**Async**

```python
result = await async_client.responses.with_raw_response.get_method_response(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MethodResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMethodResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The Resource identifier for the MethodResponse resource. |
| <code>http_method</code> | <code>str</code> | The HTTP verb of the Method resource. |
| <code>status_code</code> | <code>str</code> | The status code for the MethodResponse resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[MethodResponse](aws_api_gateway/models/method_response.py), [GetMethodResponseErrorBody](aws_api_gateway/errors/get_method_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MethodResponse](aws_api_gateway/models/method_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMethodResponseErrorBody](aws_api_gateway/errors/get_method_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_method_response(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, body: RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MethodResponse, PutMethodResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a MethodResponse to an existing Method resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.responses.with_raw_response.put_method_response(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MethodResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMethodResponseErrorBody
```

**Async**

```python
result = await async_client.responses.with_raw_response.put_method_response(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MethodResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMethodResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The Resource identifier for the Method resource. |
| <code>http_method</code> | <code>str</code> | The HTTP verb of the Method resource. |
| <code>status_code</code> | <code>str</code> | The method response's status code. |
| <code>body</code> | <code>[RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequest](aws_api_gateway/models/restapis_resources_methods_http_method_responses_status_code_request.py) \| [RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestDict](aws_api_gateway/models/restapis_resources_methods_http_method_responses_status_code_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[MethodResponse](aws_api_gateway/models/method_response.py), [PutMethodResponseErrorBody](aws_api_gateway/errors/put_method_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MethodResponse](aws_api_gateway/models/method_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutMethodResponseErrorBody](aws_api_gateway/errors/put_method_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_method_response(rest_api_id: str, resource_id: str, http_method: str, status_code: str, *, body: RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse | RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MethodResponse, UpdateMethodResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing MethodResponse resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.responses.with_raw_response.update_method_response(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MethodResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMethodResponseErrorBody
```

**Async**

```python
result = await async_client.responses.with_raw_response.update_method_response(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MethodResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMethodResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>resource_id</code> | <code>str</code> | The Resource identifier for the MethodResponse resource. |
| <code>http_method</code> | <code>str</code> | The HTTP verb of the Method resource. |
| <code>status_code</code> | <code>str</code> | The status code for the MethodResponse resource. |
| <code>body</code> | <code>[RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponse](aws_api_gateway/models/restapis_resources_methods_http_method_responses_status_code_request_update_method_response.py) \| [RestapisResourcesMethodsHttpMethodResponsesStatusCodeRequestUpdateMethodResponseDict](aws_api_gateway/models/restapis_resources_methods_http_method_responses_status_code_request_update_method_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[MethodResponse](aws_api_gateway/models/method_response.py), [UpdateMethodResponseErrorBody](aws_api_gateway/errors/update_method_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MethodResponse](aws_api_gateway/models/method_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMethodResponseErrorBody](aws_api_gateway/errors/update_method_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RestApisApi

> Source: [RestApisApi](aws_api_gateway/apis/rest_apis_api.py)

<details>
<summary><code>def create_rest_api(*, body: RestapisRequest | RestapisRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RestApi, CreateRestApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new RestApi resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rest_apis_api.with_raw_response.create_rest_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRestApiErrorBody
```

**Async**

```python
result = await async_client.rest_apis_api.with_raw_response.create_rest_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRestApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RestapisRequest](aws_api_gateway/models/restapis_request.py) \| [RestapisRequestDict](aws_api_gateway/models/restapis_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[RestApi](aws_api_gateway/models/rest_api.py), [CreateRestApiErrorBody](aws_api_gateway/errors/create_rest_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RestApi](aws_api_gateway/models/rest_api.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRestApiErrorBody](aws_api_gateway/errors/create_rest_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_rest_api(rest_api_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRestApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rest_apis_api.with_raw_response.delete_rest_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRestApiErrorBody
```

**Async**

```python
result = await async_client.rest_apis_api.with_raw_response.delete_rest_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRestApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteRestApiErrorBody](aws_api_gateway/errors/delete_rest_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRestApiErrorBody](aws_api_gateway/errors/delete_rest_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rest_api(rest_api_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RestApi, GetRestApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the RestApi resource in the collection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rest_apis_api.with_raw_response.get_rest_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRestApiErrorBody
```

**Async**

```python
result = await async_client.rest_apis_api.with_raw_response.get_rest_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRestApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[RestApi](aws_api_gateway/models/rest_api.py), [GetRestApiErrorBody](aws_api_gateway/errors/get_rest_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RestApi](aws_api_gateway/models/rest_api.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRestApiErrorBody](aws_api_gateway/errors/get_rest_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rest_apis(*, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RestApis, GetRestApisErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the RestApis resources for your collection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rest_apis_api.with_raw_response.get_rest_apis()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApis
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRestApisErrorBody
```

**Async**

```python
result = await async_client.rest_apis_api.with_raw_response.get_rest_apis()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApis
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRestApisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[RestApis](aws_api_gateway/models/rest_apis.py), [GetRestApisErrorBody](aws_api_gateway/errors/get_rest_apis_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RestApis](aws_api_gateway/models/rest_apis.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRestApisErrorBody](aws_api_gateway/errors/get_rest_apis_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_rest_api(*, failonwarnings: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RestApi, ImportRestApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A feature of the API Gateway control service for creating a new API from an external API definition file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rest_apis_api.with_raw_response.import_rest_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportRestApiErrorBody
```

**Async**

```python
result = await async_client.rest_apis_api.with_raw_response.import_rest_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportRestApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>failonwarnings</code> | <code>bool \| None</code> | A query parameter to indicate whether to rollback the API creation (true) or not (false) when a warning is encountered. The default value is false.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[RestApi](aws_api_gateway/models/rest_api.py), [ImportRestApiErrorBody](aws_api_gateway/errors/import_rest_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RestApi](aws_api_gateway/models/rest_api.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportRestApiErrorBody](aws_api_gateway/errors/import_rest_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_rest_api(rest_api_id: str, *, mode: ModeOrStr | None = None, failonwarnings: bool | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RestApi, PutRestApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A feature of the API Gateway control service for updating an existing API with an input of external API definitions. The update can take the form of merging the supplied definition into the existing API or overwriting the existing API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rest_apis_api.with_raw_response.put_rest_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRestApiErrorBody
```

**Async**

```python
result = await async_client.rest_apis_api.with_raw_response.put_rest_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRestApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>mode</code> | <code>[ModeOrStr](aws_api_gateway/models/enums/mode.py) \| None</code> | The mode query parameter to specify the update mode. Valid values are "merge" and "overwrite". By default, the update mode is "merge".<br>**Default**: <code>None</code> |
| <code>failonwarnings</code> | <code>bool \| None</code> | A query parameter to indicate whether to rollback the API update (true) or not (false) when a warning is encountered. The default value is false.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[RestApi](aws_api_gateway/models/rest_api.py), [PutRestApiErrorBody](aws_api_gateway/errors/put_rest_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RestApi](aws_api_gateway/models/rest_api.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutRestApiErrorBody](aws_api_gateway/errors/put_rest_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_rest_api(rest_api_id: str, *, body: RestapisRequestUpdateRestApi | RestapisRequestUpdateRestApiDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RestApi, UpdateRestApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about the specified API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rest_apis_api.with_raw_response.update_rest_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRestApiErrorBody
```

**Async**

```python
result = await async_client.rest_apis_api.with_raw_response.update_rest_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RestApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRestApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>body</code> | <code>[RestapisRequestUpdateRestApi](aws_api_gateway/models/restapis_request_update_rest_api.py) \| [RestapisRequestUpdateRestApiDict](aws_api_gateway/models/restapis_request_update_rest_api.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[RestApi](aws_api_gateway/models/rest_api.py), [UpdateRestApiErrorBody](aws_api_gateway/errors/update_rest_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RestApi](aws_api_gateway/models/rest_api.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRestApiErrorBody](aws_api_gateway/errors/update_rest_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Routeresponses

> Source: [Routeresponses](aws_api_gateway/apis/routeresponses.py)

<details>
<summary><code>def create_route_response(api_id: str, route_id: str, *, body: V2ApisRoutesRouteresponsesRequest | V2ApisRoutesRouteresponsesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRouteResponseResponse, CreateRouteResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a RouteResponse for a Route.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routeresponses.with_raw_response.create_route_response("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRouteResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRouteResponseErrorBody
```

**Async**

```python
result = await async_client.routeresponses.with_raw_response.create_route_response(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRouteResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRouteResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>route_id</code> | <code>str</code> | The route ID. |
| <code>body</code> | <code>[V2ApisRoutesRouteresponsesRequest](aws_api_gateway/models/v2_apis_routes_routeresponses_request.py) \| [V2ApisRoutesRouteresponsesRequestDict](aws_api_gateway/models/v2_apis_routes_routeresponses_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateRouteResponseResponse](aws_api_gateway/models/create_route_response_response.py), [CreateRouteResponseErrorBody](aws_api_gateway/errors/create_route_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRouteResponseResponse](aws_api_gateway/models/create_route_response_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRouteResponseErrorBody](aws_api_gateway/errors/create_route_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_route_response(api_id: str, route_id: str, route_response_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRouteResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a RouteResponse.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routeresponses.with_raw_response.delete_route_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteResponseErrorBody
```

**Async**

```python
result = await async_client.routeresponses.with_raw_response.delete_route_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>route_id</code> | <code>str</code> | The route ID. |
| <code>route_response_id</code> | <code>str</code> | The route response ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteRouteResponseErrorBody](aws_api_gateway/errors/delete_route_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRouteResponseErrorBody](aws_api_gateway/errors/delete_route_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_route_response(api_id: str, route_id: str, route_response_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRouteResponseResponse, GetRouteResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a RouteResponse.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routeresponses.with_raw_response.get_route_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRouteResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRouteResponseErrorBody
```

**Async**

```python
result = await async_client.routeresponses.with_raw_response.get_route_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRouteResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRouteResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>route_id</code> | <code>str</code> | The route ID. |
| <code>route_response_id</code> | <code>str</code> | The route response ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetRouteResponseResponse](aws_api_gateway/models/get_route_response_response.py), [GetRouteResponseErrorBody](aws_api_gateway/errors/get_route_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRouteResponseResponse](aws_api_gateway/models/get_route_response_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRouteResponseErrorBody](aws_api_gateway/errors/get_route_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_route_responses(api_id: str, route_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRouteResponsesResponse, GetRouteResponsesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the RouteResponses for a Route.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routeresponses.with_raw_response.get_route_responses("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRouteResponsesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRouteResponsesErrorBody
```

**Async**

```python
result = await async_client.routeresponses.with_raw_response.get_route_responses(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRouteResponsesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRouteResponsesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>route_id</code> | <code>str</code> | The route ID. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetRouteResponsesResponse](aws_api_gateway/models/get_route_responses_response.py), [GetRouteResponsesErrorBody](aws_api_gateway/errors/get_route_responses_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRouteResponsesResponse](aws_api_gateway/models/get_route_responses_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRouteResponsesErrorBody](aws_api_gateway/errors/get_route_responses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_route_response(api_id: str, route_id: str, route_response_id: str, *, body: V2ApisRoutesRouteresponsesRouteResponseIdRequest | V2ApisRoutesRouteresponsesRouteResponseIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRouteResponseResponse, UpdateRouteResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a RouteResponse.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routeresponses.with_raw_response.update_route_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRouteResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRouteResponseErrorBody
```

**Async**

```python
result = await async_client.routeresponses.with_raw_response.update_route_response(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRouteResponseResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRouteResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>route_id</code> | <code>str</code> | The route ID. |
| <code>route_response_id</code> | <code>str</code> | The route response ID. |
| <code>body</code> | <code>[V2ApisRoutesRouteresponsesRouteResponseIdRequest](aws_api_gateway/models/v2_apis_routes_routeresponses_route_response_id_request.py) \| [V2ApisRoutesRouteresponsesRouteResponseIdRequestDict](aws_api_gateway/models/v2_apis_routes_routeresponses_route_response_id_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateRouteResponseResponse](aws_api_gateway/models/update_route_response_response.py), [UpdateRouteResponseErrorBody](aws_api_gateway/errors/update_route_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRouteResponseResponse](aws_api_gateway/models/update_route_response_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRouteResponseErrorBody](aws_api_gateway/errors/update_route_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Routes

> Source: [Routes](aws_api_gateway/apis/routes.py)

<details>
<summary><code>def create_route(api_id: str, *, body: V2ApisRoutesRequest | V2ApisRoutesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRouteResult, CreateRouteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Route for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.create_route("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRouteResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRouteErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.create_route("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRouteResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRouteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>body</code> | <code>[V2ApisRoutesRequest](aws_api_gateway/models/v2_apis_routes_request.py) \| [V2ApisRoutesRequestDict](aws_api_gateway/models/v2_apis_routes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateRouteResult](aws_api_gateway/models/create_route_result.py), [CreateRouteErrorBody](aws_api_gateway/errors/create_route_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRouteResult](aws_api_gateway/models/create_route_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRouteErrorBody](aws_api_gateway/errors/create_route_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_route(api_id: str, route_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRouteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Route.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.delete_route("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.delete_route("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRouteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>route_id</code> | <code>str</code> | The route ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteRouteErrorBody](aws_api_gateway/errors/delete_route_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRouteErrorBody](aws_api_gateway/errors/delete_route_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_route(api_id: str, route_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRouteResult, GetRouteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a Route.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.get_route("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRouteResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRouteErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.get_route("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRouteResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRouteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>route_id</code> | <code>str</code> | The route ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetRouteResult](aws_api_gateway/models/get_route_result.py), [GetRouteErrorBody](aws_api_gateway/errors/get_route_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRouteResult](aws_api_gateway/models/get_route_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRouteErrorBody](aws_api_gateway/errors/get_route_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_routes(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRoutesResponse, GetRoutesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the Routes for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.get_routes("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRoutesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoutesErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.get_routes("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRoutesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoutesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetRoutesResponse](aws_api_gateway/models/get_routes_response.py), [GetRoutesErrorBody](aws_api_gateway/errors/get_routes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRoutesResponse](aws_api_gateway/models/get_routes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRoutesErrorBody](aws_api_gateway/errors/get_routes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_route(api_id: str, route_id: str, *, body: V2ApisRoutesRequestUpdateRoute | V2ApisRoutesRequestUpdateRouteDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRouteResult, UpdateRouteErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a Route.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routes.with_raw_response.update_route("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRouteResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRouteErrorBody
```

**Async**

```python
result = await async_client.routes.with_raw_response.update_route("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRouteResult
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRouteErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>route_id</code> | <code>str</code> | The route ID. |
| <code>body</code> | <code>[V2ApisRoutesRequestUpdateRoute](aws_api_gateway/models/v2_apis_routes_request_update_route.py) \| [V2ApisRoutesRequestUpdateRouteDict](aws_api_gateway/models/v2_apis_routes_request_update_route.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateRouteResult](aws_api_gateway/models/update_route_result.py), [UpdateRouteErrorBody](aws_api_gateway/errors/update_route_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRouteResult](aws_api_gateway/models/update_route_result.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRouteErrorBody](aws_api_gateway/errors/update_route_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Routingrules

> Source: [Routingrules](aws_api_gateway/apis/routingrules.py)

<details>
<summary><code>def create_routing_rule(domain_name: str, *, domain_name_id: str | None = None, body: V2DomainnamesRoutingrulesRequest | V2DomainnamesRoutingrulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRoutingRuleResponse, CreateRoutingRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a RoutingRule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routingrules.with_raw_response.create_routing_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRoutingRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRoutingRuleErrorBody
```

**Async**

```python
result = await async_client.routingrules.with_raw_response.create_routing_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRoutingRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRoutingRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>domain_name_id</code> | <code>str \| None</code> | The domain name ID.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2DomainnamesRoutingrulesRequest](aws_api_gateway/models/v2_domainnames_routingrules_request.py) \| [V2DomainnamesRoutingrulesRequestDict](aws_api_gateway/models/v2_domainnames_routingrules_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateRoutingRuleResponse](aws_api_gateway/models/create_routing_rule_response.py), [CreateRoutingRuleErrorBody](aws_api_gateway/errors/create_routing_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRoutingRuleResponse](aws_api_gateway/models/create_routing_rule_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRoutingRuleErrorBody](aws_api_gateway/errors/create_routing_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_routing_rule(domain_name: str, routing_rule_id: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRoutingRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a routing rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routingrules.with_raw_response.delete_routing_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRoutingRuleErrorBody
```

**Async**

```python
result = await async_client.routingrules.with_raw_response.delete_routing_rule(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRoutingRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>routing_rule_id</code> | <code>str</code> | The routing rule ID. |
| <code>domain_name_id</code> | <code>str \| None</code> | The domain name ID.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteRoutingRuleErrorBody](aws_api_gateway/errors/delete_routing_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRoutingRuleErrorBody](aws_api_gateway/errors/delete_routing_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_routing_rule(domain_name: str, routing_rule_id: str, *, domain_name_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRoutingRuleResponse, GetRoutingRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a routing rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routingrules.with_raw_response.get_routing_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRoutingRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoutingRuleErrorBody
```

**Async**

```python
result = await async_client.routingrules.with_raw_response.get_routing_rule(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRoutingRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoutingRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>routing_rule_id</code> | <code>str</code> | The routing rule ID. |
| <code>domain_name_id</code> | <code>str \| None</code> | The domain name ID.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetRoutingRuleResponse](aws_api_gateway/models/get_routing_rule_response.py), [GetRoutingRuleErrorBody](aws_api_gateway/errors/get_routing_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRoutingRuleResponse](aws_api_gateway/models/get_routing_rule_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRoutingRuleErrorBody](aws_api_gateway/errors/get_routing_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_routing_rules(domain_name: str, *, domain_name_id: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRoutingRulesResponse, ListRoutingRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists routing rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routingrules.with_raw_response.list_routing_rules("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRoutingRulesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRoutingRulesErrorBody
```

**Async**

```python
result = await async_client.routingrules.with_raw_response.list_routing_rules("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRoutingRulesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRoutingRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>domain_name_id</code> | <code>str \| None</code> | The domain name ID.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[ListRoutingRulesResponse](aws_api_gateway/models/list_routing_rules_response.py), [ListRoutingRulesErrorBody](aws_api_gateway/errors/list_routing_rules_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRoutingRulesResponse](aws_api_gateway/models/list_routing_rules_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRoutingRulesErrorBody](aws_api_gateway/errors/list_routing_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_routing_rule(domain_name: str, routing_rule_id: str, *, domain_name_id: str | None = None, body: V2DomainnamesRoutingrulesRequestPutRoutingRule | V2DomainnamesRoutingrulesRequestPutRoutingRuleDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutRoutingRuleResponse, PutRoutingRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a routing rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.routingrules.with_raw_response.put_routing_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutRoutingRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRoutingRuleErrorBody
```

**Async**

```python
result = await async_client.routingrules.with_raw_response.put_routing_rule(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutRoutingRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRoutingRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_name</code> | <code>str</code> | The domain name. |
| <code>routing_rule_id</code> | <code>str</code> | The routing rule ID. |
| <code>domain_name_id</code> | <code>str \| None</code> | The domain name ID.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2DomainnamesRoutingrulesRequestPutRoutingRule](aws_api_gateway/models/v2_domainnames_routingrules_request_put_routing_rule.py) \| [V2DomainnamesRoutingrulesRequestPutRoutingRuleDict](aws_api_gateway/models/v2_domainnames_routingrules_request_put_routing_rule.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[PutRoutingRuleResponse](aws_api_gateway/models/put_routing_rule_response.py), [PutRoutingRuleErrorBody](aws_api_gateway/errors/put_routing_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutRoutingRuleResponse](aws_api_gateway/models/put_routing_rule_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutRoutingRuleErrorBody](aws_api_gateway/errors/put_routing_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Sharingpolicy

> Source: [Sharingpolicy](aws_api_gateway/apis/sharingpolicy.py)

<details>
<summary><code>def delete_portal_product_sharing_policy(portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeletePortalProductSharingPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the sharing policy for a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sharingpolicy.with_raw_response.delete_portal_product_sharing_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePortalProductSharingPolicyErrorBody
```

**Async**

```python
result = await async_client.sharingpolicy.with_raw_response.delete_portal_product_sharing_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePortalProductSharingPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeletePortalProductSharingPolicyErrorBody](aws_api_gateway/errors/delete_portal_product_sharing_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeletePortalProductSharingPolicyErrorBody](aws_api_gateway/errors/delete_portal_product_sharing_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_portal_product_sharing_policy(portal_product_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPortalProductSharingPolicyResponse, GetPortalProductSharingPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the sharing policy for a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sharingpolicy.with_raw_response.get_portal_product_sharing_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPortalProductSharingPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPortalProductSharingPolicyErrorBody
```

**Async**

```python
result = await async_client.sharingpolicy.with_raw_response.get_portal_product_sharing_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPortalProductSharingPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPortalProductSharingPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetPortalProductSharingPolicyResponse](aws_api_gateway/models/get_portal_product_sharing_policy_response.py), [GetPortalProductSharingPolicyErrorBody](aws_api_gateway/errors/get_portal_product_sharing_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPortalProductSharingPolicyResponse](aws_api_gateway/models/get_portal_product_sharing_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPortalProductSharingPolicyErrorBody](aws_api_gateway/errors/get_portal_product_sharing_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_portal_product_sharing_policy(portal_product_id: str, *, body: V2PortalproductsSharingpolicyRequest | V2PortalproductsSharingpolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PutPortalProductSharingPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the sharing policy for a portal product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sharingpolicy.with_raw_response.put_portal_product_sharing_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPortalProductSharingPolicyErrorBody
```

**Async**

```python
result = await async_client.sharingpolicy.with_raw_response.put_portal_product_sharing_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPortalProductSharingPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>portal_product_id</code> | <code>str</code> | The portal product identifier. |
| <code>body</code> | <code>[V2PortalproductsSharingpolicyRequest](aws_api_gateway/models/v2_portalproducts_sharingpolicy_request.py) \| [V2PortalproductsSharingpolicyRequestDict](aws_api_gateway/models/v2_portalproducts_sharingpolicy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;dict&#91;str, Any&#93;, [PutPortalProductSharingPolicyErrorBody](aws_api_gateway/errors/put_portal_product_sharing_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PutPortalProductSharingPolicyErrorBody](aws_api_gateway/errors/put_portal_product_sharing_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](aws_api_gateway/models/access_denied_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StagesApi

> Source: [StagesApi](aws_api_gateway/apis/stages_api.py)

<details>
<summary><code>def create_stage(rest_api_id: str, *, body: RestapisStagesRequest | RestapisStagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Stage, CreateStageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Stage resource that references a pre-existing Deployment for the API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stages_api.with_raw_response.create_stage("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Stage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStageErrorBody
```

**Async**

```python
result = await async_client.stages_api.with_raw_response.create_stage("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Stage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>body</code> | <code>[RestapisStagesRequest](aws_api_gateway/models/restapis_stages_request.py) \| [RestapisStagesRequestDict](aws_api_gateway/models/restapis_stages_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Stage](aws_api_gateway/models/stage.py), [CreateStageErrorBody](aws_api_gateway/errors/create_stage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Stage](aws_api_gateway/models/stage.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStageErrorBody](aws_api_gateway/errors/create_stage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_stage_amazon_api_gateway_stages_api(api_id: str, *, body: V2ApisStagesRequest | V2ApisStagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateStageResponse, CreateStageAmazonApiGatewayStagesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Stage for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stages_api.with_raw_response.create_stage_amazon_api_gateway_stages_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStageAmazonApiGatewayStagesApiErrorBody
```

**Async**

```python
result = await async_client.stages_api.with_raw_response.create_stage_amazon_api_gateway_stages_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStageAmazonApiGatewayStagesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>body</code> | <code>[V2ApisStagesRequest](aws_api_gateway/models/v2_apis_stages_request.py) \| [V2ApisStagesRequestDict](aws_api_gateway/models/v2_apis_stages_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateStageResponse](aws_api_gateway/models/create_stage_response.py), [CreateStageAmazonApiGatewayStagesApiErrorBody](aws_api_gateway/errors/create_stage_amazon_api_gateway_stages_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateStageResponse](aws_api_gateway/models/create_stage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStageAmazonApiGatewayStagesApiErrorBody](aws_api_gateway/errors/create_stage_amazon_api_gateway_stages_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stage(rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteStageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Stage resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stages_api.with_raw_response.delete_stage("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStageErrorBody
```

**Async**

```python
result = await async_client.stages_api.with_raw_response.delete_stage("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>stage_name</code> | <code>str</code> | The name of the Stage resource to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteStageErrorBody](aws_api_gateway/errors/delete_stage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteStageErrorBody](aws_api_gateway/errors/delete_stage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stage_amazon_api_gateway_stages_api(api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteStageAmazonApiGatewayStagesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stages_api.with_raw_response.delete_stage_amazon_api_gateway_stages_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStageAmazonApiGatewayStagesApiErrorBody
```

**Async**

```python
result = await async_client.stages_api.with_raw_response.delete_stage_amazon_api_gateway_stages_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStageAmazonApiGatewayStagesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>stage_name</code> | <code>str</code> | The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteStageAmazonApiGatewayStagesApiErrorBody](aws_api_gateway/errors/delete_stage_amazon_api_gateway_stages_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteStageAmazonApiGatewayStagesApiErrorBody](aws_api_gateway/errors/delete_stage_amazon_api_gateway_stages_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stage(rest_api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Stage, GetStageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a Stage resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stages_api.with_raw_response.get_stage("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Stage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStageErrorBody
```

**Async**

```python
result = await async_client.stages_api.with_raw_response.get_stage("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Stage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>stage_name</code> | <code>str</code> | The name of the Stage resource to get information about. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Stage](aws_api_gateway/models/stage.py), [GetStageErrorBody](aws_api_gateway/errors/get_stage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Stage](aws_api_gateway/models/stage.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStageErrorBody](aws_api_gateway/errors/get_stage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stage_amazon_api_gateway_stages_api(api_id: str, stage_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStageResponse, GetStageAmazonApiGatewayStagesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a Stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stages_api.with_raw_response.get_stage_amazon_api_gateway_stages_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStageAmazonApiGatewayStagesApiErrorBody
```

**Async**

```python
result = await async_client.stages_api.with_raw_response.get_stage_amazon_api_gateway_stages_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStageAmazonApiGatewayStagesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>stage_name</code> | <code>str</code> | The stage name. Stage names can only contain alphanumeric characters, hyphens, and underscores. Maximum length is 128 characters. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetStageResponse](aws_api_gateway/models/get_stage_response.py), [GetStageAmazonApiGatewayStagesApiErrorBody](aws_api_gateway/errors/get_stage_amazon_api_gateway_stages_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStageResponse](aws_api_gateway/models/get_stage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStageAmazonApiGatewayStagesApiErrorBody](aws_api_gateway/errors/get_stage_amazon_api_gateway_stages_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stages(rest_api_id: str, *, deployment_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Stages, GetStagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more Stage resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stages_api.with_raw_response.get_stages("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Stages
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStagesErrorBody
```

**Async**

```python
result = await async_client.stages_api.with_raw_response.get_stages("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Stages
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>deployment_id</code> | <code>str \| None</code> | The stages' deployment identifiers.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Stages](aws_api_gateway/models/stages.py), [GetStagesErrorBody](aws_api_gateway/errors/get_stages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Stages](aws_api_gateway/models/stages.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStagesErrorBody](aws_api_gateway/errors/get_stages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stages_amazon_api_gateway_stages_api(api_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStagesResponse, GetStagesAmazonApiGatewayStagesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the Stages for an API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stages_api.with_raw_response.get_stages_amazon_api_gateway_stages_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStagesAmazonApiGatewayStagesApiErrorBody
```

**Async**

```python
result = await async_client.stages_api.with_raw_response.get_stages_amazon_api_gateway_stages_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStagesAmazonApiGatewayStagesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetStagesResponse](aws_api_gateway/models/get_stages_response.py), [GetStagesAmazonApiGatewayStagesApiErrorBody](aws_api_gateway/errors/get_stages_amazon_api_gateway_stages_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStagesResponse](aws_api_gateway/models/get_stages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStagesAmazonApiGatewayStagesApiErrorBody](aws_api_gateway/errors/get_stages_amazon_api_gateway_stages_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_stage(rest_api_id: str, stage_name: str, *, body: RestapisStagesRequestUpdateStage | RestapisStagesRequestUpdateStageDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Stage, UpdateStageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes information about a Stage resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stages_api.with_raw_response.update_stage("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Stage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStageErrorBody
```

**Async**

```python
result = await async_client.stages_api.with_raw_response.update_stage("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Stage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rest_api_id</code> | <code>str</code> | The string identifier of the associated RestApi. |
| <code>stage_name</code> | <code>str</code> | The name of the Stage resource to change information about. |
| <code>body</code> | <code>[RestapisStagesRequestUpdateStage](aws_api_gateway/models/restapis_stages_request_update_stage.py) \| [RestapisStagesRequestUpdateStageDict](aws_api_gateway/models/restapis_stages_request_update_stage.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Stage](aws_api_gateway/models/stage.py), [UpdateStageErrorBody](aws_api_gateway/errors/update_stage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Stage](aws_api_gateway/models/stage.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateStageErrorBody](aws_api_gateway/errors/update_stage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_stage_amazon_api_gateway_stages_api(api_id: str, stage_name: str, *, body: V2ApisStagesRequestUpdateStage | V2ApisStagesRequestUpdateStageDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateStageResponse, UpdateStageAmazonApiGatewayStagesApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a Stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stages_api.with_raw_response.update_stage_amazon_api_gateway_stages_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStageAmazonApiGatewayStagesApiErrorBody
```

**Async**

```python
result = await async_client.stages_api.with_raw_response.update_stage_amazon_api_gateway_stages_api(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStageAmazonApiGatewayStagesApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>api_id</code> | <code>str</code> | The API identifier. |
| <code>stage_name</code> | <code>str</code> | The stage name. Stage names can contain only alphanumeric characters, hyphens, and underscores, or be $default. Maximum length is 128 characters. |
| <code>body</code> | <code>[V2ApisStagesRequestUpdateStage](aws_api_gateway/models/v2_apis_stages_request_update_stage.py) \| [V2ApisStagesRequestUpdateStageDict](aws_api_gateway/models/v2_apis_stages_request_update_stage.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateStageResponse](aws_api_gateway/models/update_stage_response.py), [UpdateStageAmazonApiGatewayStagesApiErrorBody](aws_api_gateway/errors/update_stage_amazon_api_gateway_stages_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateStageResponse](aws_api_gateway/models/update_stage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateStageAmazonApiGatewayStagesApiErrorBody](aws_api_gateway/errors/update_stage_amazon_api_gateway_stages_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TagsApi

> Source: [TagsApi](aws_api_gateway/apis/tags_api.py)

<details>
<summary><code>def get_tags(resource_arn: str, *, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Tags, GetTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the Tags collection for a given resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags_api.with_raw_response.get_tags("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Tags
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTagsErrorBody
```

**Async**

```python
result = await async_client.tags_api.with_raw_response.get_tags("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Tags
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of a resource that can be tagged. |
| <code>position</code> | <code>str \| None</code> | (Not currently supported) The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | (Not currently supported) The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[Tags](aws_api_gateway/models/tags.py), [GetTagsErrorBody](aws_api_gateway/errors/get_tags_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Tags](aws_api_gateway/models/tags.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTagsErrorBody](aws_api_gateway/errors/get_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_tags_amazon_api_gateway_tags_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTagsResponse, GetTagsAmazonApiGatewayTagsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a collection of Tag resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags_api.with_raw_response.get_tags_amazon_api_gateway_tags_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTagsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTagsAmazonApiGatewayTagsApiErrorBody
```

**Async**

```python
result = await async_client.tags_api.with_raw_response.get_tags_amazon_api_gateway_tags_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTagsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTagsAmazonApiGatewayTagsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The resource ARN for the tag. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetTagsResponse](aws_api_gateway/models/get_tags_response.py), [GetTagsAmazonApiGatewayTagsApiErrorBody](aws_api_gateway/errors/get_tags_amazon_api_gateway_tags_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTagsResponse](aws_api_gateway/models/get_tags_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTagsAmazonApiGatewayTagsApiErrorBody](aws_api_gateway/errors/get_tags_amazon_api_gateway_tags_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates a tag on a given resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags_api.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags_api.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of a resource that can be tagged. |
| <code>body</code> | <code>[TagsRequest](aws_api_gateway/models/tags_request.py) \| [TagsRequestDict](aws_api_gateway/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [TagResourceErrorBody](aws_api_gateway/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](aws_api_gateway/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource1(resource_arn: str, *, body: V2TagsRequest | V2TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResource1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Tag resource to represent a tag.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags_api.with_raw_response.tag_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource1ErrorBody
```

**Async**

```python
result = await async_client.tags_api.with_raw_response.tag_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The resource ARN for the tag. |
| <code>body</code> | <code>[V2TagsRequest](aws_api_gateway/models/v2_tags_request.py) \| [V2TagsRequestDict](aws_api_gateway/models/v2_tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResource1ErrorBody](aws_api_gateway/errors/tag_resource1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResource1ErrorBody](aws_api_gateway/errors/tag_resource1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag from a given resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags_api.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags_api.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of a resource that can be tagged. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The Tag keys to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [UntagResourceErrorBody](aws_api_gateway/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](aws_api_gateway/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource1(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UntagResource1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Tag.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags_api.with_raw_response.untag_resource1("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource1ErrorBody
```

**Async**

```python
result = await async_client.tags_api.with_raw_response.untag_resource1("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The resource ARN for the tag. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The Tag keys to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [UntagResource1ErrorBody](aws_api_gateway/errors/untag_resource1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UntagResource1ErrorBody](aws_api_gateway/errors/untag_resource1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 409 | <code>[ApigatewayConflictException](aws_api_gateway/models/apigateway_conflict_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UsagePlansApi

> Source: [UsagePlansApi](aws_api_gateway/apis/usage_plans_api.py)

<details>
<summary><code>def create_usage_plan(*, body: UsageplansRequest | UsageplansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UsagePlan, CreateUsagePlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a usage plan with the throttle and quota limits, as well as the associated API stages, specified in the payload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.usage_plans_api.with_raw_response.create_usage_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlan
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUsagePlanErrorBody
```

**Async**

```python
result = await async_client.usage_plans_api.with_raw_response.create_usage_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlan
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUsagePlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UsageplansRequest](aws_api_gateway/models/usageplans_request.py) \| [UsageplansRequestDict](aws_api_gateway/models/usageplans_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UsagePlan](aws_api_gateway/models/usage_plan.py), [CreateUsagePlanErrorBody](aws_api_gateway/errors/create_usage_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UsagePlan](aws_api_gateway/models/usage_plan.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateUsagePlanErrorBody](aws_api_gateway/errors/create_usage_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_usage_plan(usage_plan_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteUsagePlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a usage plan of a given plan Id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.usage_plans_api.with_raw_response.delete_usage_plan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUsagePlanErrorBody
```

**Async**

```python
result = await async_client.usage_plans_api.with_raw_response.delete_usage_plan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUsagePlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>usage_plan_id</code> | <code>str</code> | The Id of the to-be-deleted usage plan. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteUsagePlanErrorBody](aws_api_gateway/errors/delete_usage_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteUsagePlanErrorBody](aws_api_gateway/errors/delete_usage_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_usage_plan(usage_plan_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UsagePlan, GetUsagePlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a usage plan of a given plan identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.usage_plans_api.with_raw_response.get_usage_plan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlan
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsagePlanErrorBody
```

**Async**

```python
result = await async_client.usage_plans_api.with_raw_response.get_usage_plan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlan
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsagePlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>usage_plan_id</code> | <code>str</code> | The identifier of the UsagePlan resource to be retrieved. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UsagePlan](aws_api_gateway/models/usage_plan.py), [GetUsagePlanErrorBody](aws_api_gateway/errors/get_usage_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UsagePlan](aws_api_gateway/models/usage_plan.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUsagePlanErrorBody](aws_api_gateway/errors/get_usage_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_usage_plans(*, position: str | None = None, key_id: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UsagePlans, GetUsagePlansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all the usage plans of the caller's account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.usage_plans_api.with_raw_response.get_usage_plans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlans
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsagePlansErrorBody
```

**Async**

```python
result = await async_client.usage_plans_api.with_raw_response.get_usage_plans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlans
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsagePlansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>key_id</code> | <code>str \| None</code> | The identifier of the API key associated with the usage plans.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UsagePlans](aws_api_gateway/models/usage_plans.py), [GetUsagePlansErrorBody](aws_api_gateway/errors/get_usage_plans_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UsagePlans](aws_api_gateway/models/usage_plans.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUsagePlansErrorBody](aws_api_gateway/errors/get_usage_plans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_usage_plan(usage_plan_id: str, *, body: UsageplansRequestUpdateUsagePlan | UsageplansRequestUpdateUsagePlanDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UsagePlan, UpdateUsagePlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a usage plan of a given plan Id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.usage_plans_api.with_raw_response.update_usage_plan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlan
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUsagePlanErrorBody
```

**Async**

```python
result = await async_client.usage_plans_api.with_raw_response.update_usage_plan("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UsagePlan
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUsagePlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>usage_plan_id</code> | <code>str</code> | The Id of the to-be-updated usage plan. |
| <code>body</code> | <code>[UsageplansRequestUpdateUsagePlan](aws_api_gateway/models/usageplans_request_update_usage_plan.py) \| [UsageplansRequestUpdateUsagePlanDict](aws_api_gateway/models/usageplans_request_update_usage_plan.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UsagePlan](aws_api_gateway/models/usage_plan.py), [UpdateUsagePlanErrorBody](aws_api_gateway/errors/update_usage_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UsagePlan](aws_api_gateway/models/usage_plan.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateUsagePlanErrorBody](aws_api_gateway/errors/update_usage_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## VpclinksApi

> Source: [VpclinksApi](aws_api_gateway/apis/vpclinks_api.py)

<details>
<summary><code>def create_vpc_link(*, body: VpclinksRequest | VpclinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VpcLink, CreateVpcLinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a VPC link, under the caller's account in a selected region, in an asynchronous operation that typically takes 2-4 minutes to complete and become operational. The caller must have permissions to create and update VPC Endpoint services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpclinks_api.with_raw_response.create_vpc_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VpcLink
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcLinkErrorBody
```

**Async**

```python
result = await async_client.vpclinks_api.with_raw_response.create_vpc_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VpcLink
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[VpclinksRequest](aws_api_gateway/models/vpclinks_request.py) \| [VpclinksRequestDict](aws_api_gateway/models/vpclinks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[VpcLink](aws_api_gateway/models/vpc_link.py), [CreateVpcLinkErrorBody](aws_api_gateway/errors/create_vpc_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VpcLink](aws_api_gateway/models/vpc_link.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateVpcLinkErrorBody](aws_api_gateway/errors/create_vpc_link_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_vpc_link1(*, body: V2VpclinksRequest | V2VpclinksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateVpcLinkResponse, CreateVpcLink1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a VPC link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpclinks_api.with_raw_response.create_vpc_link1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVpcLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcLink1ErrorBody
```

**Async**

```python
result = await async_client.vpclinks_api.with_raw_response.create_vpc_link1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateVpcLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVpcLink1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V2VpclinksRequest](aws_api_gateway/models/v2_vpclinks_request.py) \| [V2VpclinksRequestDict](aws_api_gateway/models/v2_vpclinks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[CreateVpcLinkResponse](aws_api_gateway/models/create_vpc_link_response.py), [CreateVpcLink1ErrorBody](aws_api_gateway/errors/create_vpc_link1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateVpcLinkResponse](aws_api_gateway/models/create_vpc_link_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateVpcLink1ErrorBody](aws_api_gateway/errors/create_vpc_link1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vpc_link(vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteVpcLinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing VpcLink of a specified identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpclinks_api.with_raw_response.delete_vpc_link("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcLinkErrorBody
```

**Async**

```python
result = await async_client.vpclinks_api.with_raw_response.delete_vpc_link("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vpc_link_id</code> | <code>str</code> | The identifier of the VpcLink. It is used in an Integration to reference this VpcLink. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;str, [DeleteVpcLinkErrorBody](aws_api_gateway/errors/delete_vpc_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteVpcLinkErrorBody](aws_api_gateway/errors/delete_vpc_link_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vpc_link1(vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteVpcLink1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a VPC link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpclinks_api.with_raw_response.delete_vpc_link1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcLink1ErrorBody
```

**Async**

```python
result = await async_client.vpclinks_api.with_raw_response.delete_vpc_link1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVpcLink1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vpc_link_id</code> | <code>str</code> | The ID of the VPC link. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteVpcLink1ErrorBody](aws_api_gateway/errors/delete_vpc_link1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteVpcLink1ErrorBody](aws_api_gateway/errors/delete_vpc_link1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vpc_link(vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VpcLink, GetVpcLinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a specified VPC link under the caller's account in a region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpclinks_api.with_raw_response.get_vpc_link("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VpcLink
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpcLinkErrorBody
```

**Async**

```python
result = await async_client.vpclinks_api.with_raw_response.get_vpc_link("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VpcLink
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpcLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vpc_link_id</code> | <code>str</code> | The identifier of the VpcLink. It is used in an Integration to reference this VpcLink. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[VpcLink](aws_api_gateway/models/vpc_link.py), [GetVpcLinkErrorBody](aws_api_gateway/errors/get_vpc_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VpcLink](aws_api_gateway/models/vpc_link.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetVpcLinkErrorBody](aws_api_gateway/errors/get_vpc_link_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vpc_link1(vpc_link_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetVpcLinkResponse, GetVpcLink1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a VPC link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpclinks_api.with_raw_response.get_vpc_link1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVpcLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpcLink1ErrorBody
```

**Async**

```python
result = await async_client.vpclinks_api.with_raw_response.get_vpc_link1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVpcLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpcLink1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vpc_link_id</code> | <code>str</code> | The ID of the VPC link. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetVpcLinkResponse](aws_api_gateway/models/get_vpc_link_response.py), [GetVpcLink1ErrorBody](aws_api_gateway/errors/get_vpc_link1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetVpcLinkResponse](aws_api_gateway/models/get_vpc_link_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetVpcLink1ErrorBody](aws_api_gateway/errors/get_vpc_link1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vpc_links(*, position: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VpcLinks, GetVpcLinksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the VpcLinks collection under the caller's account in a selected region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpclinks_api.with_raw_response.get_vpc_links()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VpcLinks
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpcLinksErrorBody
```

**Async**

```python
result = await async_client.vpclinks_api.with_raw_response.get_vpc_links()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VpcLinks
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpcLinksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>position</code> | <code>str \| None</code> | The current pagination position in the paged result set.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of returned results per page. The default value is 25 and the maximum value is 500.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[VpcLinks](aws_api_gateway/models/vpc_links.py), [GetVpcLinksErrorBody](aws_api_gateway/errors/get_vpc_links_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VpcLinks](aws_api_gateway/models/vpc_links.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetVpcLinksErrorBody](aws_api_gateway/errors/get_vpc_links_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](aws_api_gateway/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vpc_links_amazon_api_gateway_vpclinks_api(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetVpcLinksResponse, GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a collection of VPC links.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpclinks_api.with_raw_response.get_vpc_links_amazon_api_gateway_vpclinks_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVpcLinksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody
```

**Async**

```python
result = await async_client.vpclinks_api.with_raw_response.get_vpc_links_amazon_api_gateway_vpclinks_api()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetVpcLinksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of elements to be returned for this resource.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The next page of elements from this collection. Not valid for the last element of the collection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[GetVpcLinksResponse](aws_api_gateway/models/get_vpc_links_response.py), [GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody](aws_api_gateway/errors/get_vpc_links_amazon_api_gateway_vpclinks_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetVpcLinksResponse](aws_api_gateway/models/get_vpc_links_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetVpcLinksAmazonApiGatewayVpclinksApiErrorBody](aws_api_gateway/errors/get_vpc_links_amazon_api_gateway_vpclinks_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_vpc_link(vpc_link_id: str, *, body: VpclinksRequestUpdateVpcLink | VpclinksRequestUpdateVpcLinkDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VpcLink, UpdateVpcLinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing VpcLink of a specified identifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpclinks_api.with_raw_response.update_vpc_link("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VpcLink
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpcLinkErrorBody
```

**Async**

```python
result = await async_client.vpclinks_api.with_raw_response.update_vpc_link("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VpcLink
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpcLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vpc_link_id</code> | <code>str</code> | The identifier of the VpcLink. It is used in an Integration to reference this VpcLink. |
| <code>body</code> | <code>[VpclinksRequestUpdateVpcLink](aws_api_gateway/models/vpclinks_request_update_vpc_link.py) \| [VpclinksRequestUpdateVpcLinkDict](aws_api_gateway/models/vpclinks_request_update_vpc_link.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[VpcLink](aws_api_gateway/models/vpc_link.py), [UpdateVpcLinkErrorBody](aws_api_gateway/errors/update_vpc_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VpcLink](aws_api_gateway/models/vpc_link.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateVpcLinkErrorBody](aws_api_gateway/errors/update_vpc_link_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](aws_api_gateway/models/bad_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](aws_api_gateway/models/unauthorized_exception.py)</code> |
| 404 | <code>[NotFoundException](aws_api_gateway/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](aws_api_gateway/models/conflict_exception.py)</code> |
| 429 | <code>[LimitExceededException](aws_api_gateway/models/limit_exceeded_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_vpc_link1(vpc_link_id: str, *, body: V2VpclinksRequestUpdateVpcLink | V2VpclinksRequestUpdateVpcLinkDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateVpcLinkResponse, UpdateVpcLink1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a VPC link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vpclinks_api.with_raw_response.update_vpc_link1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVpcLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpcLink1ErrorBody
```

**Async**

```python
result = await async_client.vpclinks_api.with_raw_response.update_vpc_link1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateVpcLinkResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVpcLink1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vpc_link_id</code> | <code>str</code> | The ID of the VPC link. |
| <code>body</code> | <code>[V2VpclinksRequestUpdateVpcLink](aws_api_gateway/models/v2_vpclinks_request_update_vpc_link.py) \| [V2VpclinksRequestUpdateVpcLinkDict](aws_api_gateway/models/v2_vpclinks_request_update_vpc_link.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aws_api_gateway/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aws_api_gateway/core/results.py)&#91;[UpdateVpcLinkResponse](aws_api_gateway/models/update_vpc_link_response.py), [UpdateVpcLink1ErrorBody](aws_api_gateway/errors/update_vpc_link1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateVpcLinkResponse](aws_api_gateway/models/update_vpc_link_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateVpcLink1ErrorBody](aws_api_gateway/errors/update_vpc_link1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApigatewayBadRequestException](aws_api_gateway/models/apigateway_bad_request_exception.py)</code> |
| 404 | <code>[ApigatewayNotFoundException](aws_api_gateway/models/apigateway_not_found_exception.py)</code> |
| 429 | <code>[ApigatewayTooManyRequestsException](aws_api_gateway/models/apigateway_too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](aws_api_gateway/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

