# auth_user

## Module Functions
### Reads and updates UserModel fields
Accepts GET, PUT, PATCH methods. <a name="list"></a>

Default accepted fields: username, first_name, last_name
Default display fields: pk, username, email, first_name, last_name
Read-only fields: pk, email

Returns UserModel fields.

**API Endpoint**: `GET /v1/auth/user/`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.auth.user.list()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.auth.user.list()

```

### Reads and updates UserModel fields
Accepts GET, PUT, PATCH methods. <a name="patch"></a>

Default accepted fields: username, first_name, last_name
Default display fields: pk, username, email, first_name, last_name
Read-only fields: pk, email

Returns UserModel fields.

**API Endpoint**: `PATCH /v1/auth/user/`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `username` | ✓ | Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only. | `"string"` |
| `email` | ✗ |  | `"mail@example.com"` |
| `first_name` | ✗ |  | `"string"` |
| `last_name` | ✗ |  | `"string"` |
| `pk` | ✗ |  | `123` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.auth.user.patch(username="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.auth.user.patch(username="string")

```

### Reads and updates UserModel fields
Accepts GET, PUT, PATCH methods. <a name="update"></a>

Default accepted fields: username, first_name, last_name
Default display fields: pk, username, email, first_name, last_name
Read-only fields: pk, email

Returns UserModel fields.

**API Endpoint**: `PUT /v1/auth/user/`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `username` | ✓ | Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only. | `"string"` |
| `email` | ✗ |  | `"mail@example.com"` |
| `first_name` | ✗ |  | `"string"` |
| `last_name` | ✗ |  | `"string"` |
| `pk` | ✗ |  | `123` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.auth.user.update(username="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.auth.user.update(username="string")

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

