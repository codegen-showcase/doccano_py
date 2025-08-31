# projects_relation_types

## Module Functions
### DELETE /v1/projects/{project_id}/relation-types <a name="bulk_delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/relation-types`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.relation_types.bulk_delete(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.relation_types.bulk_delete(project_id="string")

```

### DELETE /v1/projects/{project_id}/relation-types/{label_id} <a name="delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/relation-types/{label_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `label_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.relation_types.delete(label_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.relation_types.delete(
    label_id="string", project_id="string"
)

```

### GET /v1/projects/{project_id}/relation-types <a name="list"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/relation-types`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.relation_types.list(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.relation_types.list(project_id="string")

```

### GET /v1/projects/{project_id}/relation-types/{label_id} <a name="get"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/relation-types/{label_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `label_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.relation_types.get(label_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.relation_types.get(label_id="string", project_id="string")

```

### PATCH /v1/projects/{project_id}/relation-types/{label_id} <a name="patch"></a>



**API Endpoint**: `PATCH /v1/projects/{project_id}/relation-types/{label_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `label_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `text` | ✓ |  | `"string"` |
| `background_color` | ✗ |  | `"string"` |
| `id` | ✗ |  | `123` |
| `prefix_key` | ✗ |  | `"ctrl"` |
| `suffix_key` | ✗ |  | `"0"` |
| `text_color` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.relation_types.patch(
    label_id="string", project_id="string", text="string"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.relation_types.patch(
    label_id="string", project_id="string", text="string"
)

```

### POST /v1/projects/{project_id}/relation-types <a name="create"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/relation-types`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |
| `text` | ✓ |  | `"string"` |
| `background_color` | ✗ |  | `"string"` |
| `id` | ✗ |  | `123` |
| `prefix_key` | ✗ |  | `"ctrl"` |
| `suffix_key` | ✗ |  | `"0"` |
| `text_color` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.relation_types.create(project_id="string", text="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.relation_types.create(project_id="string", text="string")

```

### PUT /v1/projects/{project_id}/relation-types/{label_id} <a name="update"></a>



**API Endpoint**: `PUT /v1/projects/{project_id}/relation-types/{label_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `label_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `text` | ✓ |  | `"string"` |
| `background_color` | ✗ |  | `"string"` |
| `id` | ✗ |  | `123` |
| `prefix_key` | ✗ |  | `"ctrl"` |
| `suffix_key` | ✗ |  | `"0"` |
| `text_color` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.relation_types.update(
    label_id="string", project_id="string", text="string"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.relation_types.update(
    label_id="string", project_id="string", text="string"
)

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

