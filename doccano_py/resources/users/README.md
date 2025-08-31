# users

## Module Functions
### GET /v1/users <a name="list"></a>



**API Endpoint**: `GET /v1/users`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `q` | ✗ | A search term. | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.users.list()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.users.list()

```

### POST /v1/users/create <a name="create"></a>



**API Endpoint**: `POST /v1/users/create`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `password1` | ✓ |  | `"string"` |
| `password2` | ✓ |  | `"string"` |
| `username` | ✓ |  | `"string"` |
| `email` | ✗ |  | `"mail@example.com"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.users.create(password1="string", password2="string", username="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.users.create(
    password1="string", password2="string", username="string"
)

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

