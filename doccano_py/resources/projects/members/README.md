# projects_members

## Module Functions
### DELETE /v1/projects/{project_id}/members <a name="delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/members`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.members.delete(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.members.delete(project_id="string")

```

### GET /v1/projects/{project_id}/members <a name="list"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/members`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |
| `user` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.members.list(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.members.list(project_id="string")

```

### GET /v1/projects/{project_id}/members/{member_id} <a name="get"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/members/{member_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `member_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.members.get(member_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.members.get(member_id="string", project_id="string")

```

### PATCH /v1/projects/{project_id}/members/{member_id} <a name="patch"></a>



**API Endpoint**: `PATCH /v1/projects/{project_id}/members/{member_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `member_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `role` | ✓ |  | `123` |
| `user` | ✓ |  | `123` |
| `id` | ✗ |  | `123` |
| `rolename` | ✗ |  | `"string"` |
| `username` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.members.patch(
    member_id="string", project_id="string", role=123, user=123
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.members.patch(
    member_id="string", project_id="string", role=123, user=123
)

```

### POST /v1/projects/{project_id}/members <a name="create"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/members`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |
| `role` | ✓ |  | `123` |
| `user` | ✓ |  | `123` |
| `id` | ✗ |  | `123` |
| `rolename` | ✗ |  | `"string"` |
| `username` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.members.create(project_id="string", role=123, user=123)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.members.create(project_id="string", role=123, user=123)

```

### PUT /v1/projects/{project_id}/members/{member_id} <a name="update"></a>



**API Endpoint**: `PUT /v1/projects/{project_id}/members/{member_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `member_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `role` | ✓ |  | `123` |
| `user` | ✓ |  | `123` |
| `id` | ✗ |  | `123` |
| `rolename` | ✗ |  | `"string"` |
| `username` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.members.update(
    member_id="string", project_id="string", role=123, user=123
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.members.update(
    member_id="string", project_id="string", role=123, user=123
)

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

