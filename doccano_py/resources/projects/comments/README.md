# projects_comments

## Module Functions
### DELETE /v1/projects/{project_id}/comments <a name="bulk_delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/comments`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.comments.bulk_delete(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.comments.bulk_delete(project_id="string")

```

### DELETE /v1/projects/{project_id}/comments/{comment_id} <a name="delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/comments/{comment_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `comment_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.comments.delete(comment_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.comments.delete(comment_id="string", project_id="string")

```

### GET /v1/projects/{project_id}/comments <a name="list"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/comments`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |
| `limit` | ✗ | Number of results to return per page. | `123` |
| `offset` | ✗ | The initial index from which to return the results. | `123` |
| `ordering` | ✗ | Which field to use when ordering the results. | `"string"` |
| `q` | ✗ | A search term. | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.comments.list(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.comments.list(project_id="string")

```

### GET /v1/projects/{project_id}/comments/{comment_id} <a name="get"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/comments/{comment_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `comment_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.comments.get(comment_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.comments.get(comment_id="string", project_id="string")

```

### PATCH /v1/projects/{project_id}/comments/{comment_id} <a name="patch"></a>



**API Endpoint**: `PATCH /v1/projects/{project_id}/comments/{comment_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `comment_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `text` | ✓ |  | `"string"` |
| `created_at` | ✗ |  | `"1970-01-01T00:00:00"` |
| `example` | ✗ |  | `123` |
| `id` | ✗ |  | `123` |
| `user` | ✗ |  | `123` |
| `username` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.comments.patch(
    comment_id="string", project_id="string", text="string"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.comments.patch(
    comment_id="string", project_id="string", text="string"
)

```

### POST /v1/projects/{project_id}/comments <a name="create"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/comments`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |
| `text` | ✓ |  | `"string"` |
| `created_at` | ✗ |  | `"1970-01-01T00:00:00"` |
| `example` | ✗ |  | `123` |
| `id` | ✗ |  | `123` |
| `user` | ✗ |  | `123` |
| `username` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.comments.create(project_id="string", text="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.comments.create(project_id="string", text="string")

```

### PUT /v1/projects/{project_id}/comments/{comment_id} <a name="update"></a>



**API Endpoint**: `PUT /v1/projects/{project_id}/comments/{comment_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `comment_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `text` | ✓ |  | `"string"` |
| `created_at` | ✗ |  | `"1970-01-01T00:00:00"` |
| `example` | ✗ |  | `123` |
| `id` | ✗ |  | `123` |
| `user` | ✗ |  | `123` |
| `username` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.comments.update(
    comment_id="string", project_id="string", text="string"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.comments.update(
    comment_id="string", project_id="string", text="string"
)

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

