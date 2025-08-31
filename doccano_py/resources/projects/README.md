# projects

## Module Functions
### DELETE /v1/projects <a name="bulk_delete"></a>



**API Endpoint**: `DELETE /v1/projects`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.bulk_delete()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.bulk_delete()

```

### DELETE /v1/projects/{project_id} <a name="delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.delete(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.delete(project_id="string")

```

### GET /v1/projects <a name="list"></a>



**API Endpoint**: `GET /v1/projects`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `limit` | ✗ | Number of results to return per page. | `123` |
| `offset` | ✗ | The initial index from which to return the results. | `123` |
| `ordering` | ✗ | Which field to use when ordering the results. | `"string"` |
| `q` | ✗ | A search term. | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.list()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.list()

```

### GET /v1/projects/{project_id} <a name="get"></a>



**API Endpoint**: `GET /v1/projects/{project_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.get(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.get(project_id="string")

```

### PATCH /v1/projects/{project_id} <a name="patch"></a>



**API Endpoint**: `PATCH /v1/projects/{project_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{}` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.patch(data={}, project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.patch(data={}, project_id="string")

```

### POST /v1/projects <a name="create"></a>



**API Endpoint**: `POST /v1/projects`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{}` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.create(data={})

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.create(data={})

```

### POST /v1/projects/{project_id}/clone <a name="clone"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/clone`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.clone(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.clone(project_id="string")

```

### PUT /v1/projects/{project_id} <a name="update"></a>



**API Endpoint**: `PUT /v1/projects/{project_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `data` | ✓ |  | `{}` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.update(data={}, project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.update(data={}, project_id="string")

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

## Submodules
- [assignments](assignments/README.md) - assignments
- [auto_labeling](auto_labeling/README.md) - auto_labeling
- [catalog](catalog/README.md) - catalog
- [category_type_upload](category_type_upload/README.md) - category_type_upload
- [category_types](category_types/README.md) - category_types
- [comments](comments/README.md) - comments
- [download](download/README.md) - download
- [download_format](download_format/README.md) - download_format
- [examples](examples/README.md) - examples
- [members](members/README.md) - members
- [metrics](metrics/README.md) - metrics
- [my_role](my_role/README.md) - my_role
- [relation_type_upload](relation_type_upload/README.md) - relation_type_upload
- [relation_types](relation_types/README.md) - relation_types
- [span_type_upload](span_type_upload/README.md) - span_type_upload
- [span_types](span_types/README.md) - span_types
- [tags](tags/README.md) - tags
- [upload](upload/README.md) - upload

