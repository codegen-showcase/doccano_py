# auth

## Module Functions
### Calls Django logout method and delete the Token object
assigned to the current User object. <a name="list"></a>

Accepts/Returns nothing.

**API Endpoint**: `GET /v1/auth/logout/`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.auth.list()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.auth.list()

```

### POST /v1/auth/login/ <a name="login"></a>

Check the credentials and return the REST Token
if the credentials are valid and authenticated.
Calls Django Auth login method to register User ID
in Django session framework

Accept the following POST parameters: username, password
Return the REST Framework Token Object's key.

**API Endpoint**: `POST /v1/auth/login/`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `password` | ✓ |  | `"string"` |
| `email` | ✗ |  | `"mail@example.com"` |
| `username` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.auth.login(password="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.auth.login(password="string")

```

### Calls Django logout method and delete the Token object
assigned to the current User object. <a name="logout"></a>

Accepts/Returns nothing.

**API Endpoint**: `POST /v1/auth/logout/`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.auth.logout()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.auth.logout()

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

## Submodules
- [password](password/README.md) - password
- [user](user/README.md) - user

