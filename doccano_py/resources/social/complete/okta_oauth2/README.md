# social_complete_okta_oauth2

## Module Functions
### POST /social/complete/okta-oauth2/ <a name="create"></a>



**API Endpoint**: `POST /social/complete/okta-oauth2/`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `access_token` | ✗ |  | `"string"` |
| `code` | ✗ |  | `"string"` |
| `id_token` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.social.complete.okta_oauth2.create()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.social.complete.okta_oauth2.create()

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

