# projects_examples

## Module Functions
### DELETE /v1/projects/{project_id}/examples <a name="bulk_delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/examples`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.examples.bulk_delete(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.examples.bulk_delete(project_id="string")

```

### DELETE /v1/projects/{project_id}/examples/{example_id} <a name="delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/examples/{example_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `example_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.examples.delete(example_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.examples.delete(example_id="string", project_id="string")

```

### GET /v1/projects/{project_id}/examples <a name="list"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/examples`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |
| `confirmed` | ✗ |  | `"string"` |
| `created_at` | ✗ |  | `"string"` |
| `label` | ✗ |  | `"string"` |
| `limit` | ✗ | Number of results to return per page. | `123` |
| `offset` | ✗ | The initial index from which to return the results. | `123` |
| `ordering` | ✗ | Which field to use when ordering the results. | `"string"` |
| `project` | ✗ |  | `"string"` |
| `q` | ✗ | A search term. | `"string"` |
| `text` | ✗ |  | `"string"` |
| `updated_at` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.examples.list(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.examples.list(project_id="string")

```

### GET /v1/projects/{project_id}/examples/{example_id} <a name="get"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/examples/{example_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `example_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.examples.get(example_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.examples.get(example_id="string", project_id="string")

```

### PATCH /v1/projects/{project_id}/examples/{example_id} <a name="patch"></a>



**API Endpoint**: `PATCH /v1/projects/{project_id}/examples/{example_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `example_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `annotation_approver` | ✗ |  | `"string"` |
| `assignments` | ✗ |  | `"string"` |
| `comment_count` | ✗ |  | `"string"` |
| `filename` | ✗ |  | `"http://www.example.com"` |
| `id` | ✗ |  | `123` |
| `is_confirmed` | ✗ |  | `"string"` |
| `meta` | ✗ |  | `{}` |
| `score` | ✗ |  | `123.0` |
| `text` | ✗ |  | `"string"` |
| `upload_name` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.examples.patch(example_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.examples.patch(example_id="string", project_id="string")

```

### POST /v1/projects/{project_id}/examples <a name="create"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/examples`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |
| `annotation_approver` | ✗ |  | `"string"` |
| `assignments` | ✗ |  | `"string"` |
| `comment_count` | ✗ |  | `"string"` |
| `filename` | ✗ |  | `"http://www.example.com"` |
| `id` | ✗ |  | `123` |
| `is_confirmed` | ✗ |  | `"string"` |
| `meta` | ✗ |  | `{}` |
| `score` | ✗ |  | `123.0` |
| `text` | ✗ |  | `"string"` |
| `upload_name` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.examples.create(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.examples.create(project_id="string")

```

### PUT /v1/projects/{project_id}/examples/{example_id} <a name="update"></a>



**API Endpoint**: `PUT /v1/projects/{project_id}/examples/{example_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `example_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `annotation_approver` | ✗ |  | `"string"` |
| `assignments` | ✗ |  | `"string"` |
| `comment_count` | ✗ |  | `"string"` |
| `filename` | ✗ |  | `"http://www.example.com"` |
| `id` | ✗ |  | `123` |
| `is_confirmed` | ✗ |  | `"string"` |
| `meta` | ✗ |  | `{}` |
| `score` | ✗ |  | `123.0` |
| `text` | ✗ |  | `"string"` |
| `upload_name` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.examples.update(example_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.examples.update(example_id="string", project_id="string")

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

## Submodules
- [states](states/README.md) - states

