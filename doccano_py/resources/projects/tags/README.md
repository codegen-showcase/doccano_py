# projects_tags

## Module Functions
### DELETE /v1/projects/{project_id}/tags/{tag_id} <a name="delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/tags/{tag_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |
| `tag_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.tags.delete(project_id="string", tag_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.tags.delete(project_id="string", tag_id="string")

```

### GET /v1/projects/{project_id}/tags <a name="list"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/tags`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.tags.list(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.tags.list(project_id="string")

```

### POST /v1/projects/{project_id}/tags <a name="create"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/tags`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |
| `text` | ✓ |  | `"string"` |
| `id` | ✗ |  | `123` |
| `project` | ✗ |  | `123` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.tags.create(project_id="string", text="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.tags.create(project_id="string", text="string")

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

