# projects_assignments

## Module Functions
### DELETE /v1/projects/{project_id}/assignments/reset <a name="reset"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/assignments/reset`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.assignments.reset(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.assignments.reset(project_id="string")

```

### DELETE /v1/projects/{project_id}/assignments/{assignment_id} <a name="delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/assignments/{assignment_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `assignment_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.assignments.delete(assignment_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.assignments.delete(
    assignment_id="string", project_id="string"
)

```

### GET /v1/projects/{project_id}/assignments <a name="list"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/assignments`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |
| `limit` | ✗ | Number of results to return per page. | `123` |
| `offset` | ✗ | The initial index from which to return the results. | `123` |
| `ordering` | ✗ | Which field to use when ordering the results. | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.assignments.list(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.assignments.list(project_id="string")

```

### GET /v1/projects/{project_id}/assignments/{assignment_id} <a name="get"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/assignments/{assignment_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `assignment_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.assignments.get(assignment_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.assignments.get(assignment_id="string", project_id="string")

```

### PATCH /v1/projects/{project_id}/assignments/{assignment_id} <a name="patch"></a>



**API Endpoint**: `PATCH /v1/projects/{project_id}/assignments/{assignment_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `assignee` | ✓ |  | `123` |
| `assignment_id` | ✓ |  | `"string"` |
| `example` | ✓ |  | `123` |
| `project_id` | ✓ |  | `"string"` |
| `created_at` | ✗ |  | `"1970-01-01T00:00:00"` |
| `id` | ✗ |  | `"3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a"` |
| `updated_at` | ✗ |  | `"1970-01-01T00:00:00"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.assignments.patch(
    assignee=123, assignment_id="string", example=123, project_id="string"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.assignments.patch(
    assignee=123, assignment_id="string", example=123, project_id="string"
)

```

### POST /v1/projects/{project_id}/assignments <a name="create"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/assignments`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `assignee` | ✓ |  | `123` |
| `example` | ✓ |  | `123` |
| `project_id` | ✓ |  | `"string"` |
| `created_at` | ✗ |  | `"1970-01-01T00:00:00"` |
| `id` | ✗ |  | `"3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a"` |
| `updated_at` | ✗ |  | `"1970-01-01T00:00:00"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.assignments.create(assignee=123, example=123, project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.assignments.create(
    assignee=123, example=123, project_id="string"
)

```

### POST /v1/projects/{project_id}/assignments/bulk_assign <a name="bulk_assign"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/assignments/bulk_assign`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.assignments.bulk_assign(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.assignments.bulk_assign(project_id="string")

```

### PUT /v1/projects/{project_id}/assignments/{assignment_id} <a name="update"></a>



**API Endpoint**: `PUT /v1/projects/{project_id}/assignments/{assignment_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `assignee` | ✓ |  | `123` |
| `assignment_id` | ✓ |  | `"string"` |
| `example` | ✓ |  | `123` |
| `project_id` | ✓ |  | `"string"` |
| `created_at` | ✗ |  | `"1970-01-01T00:00:00"` |
| `id` | ✗ |  | `"3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a"` |
| `updated_at` | ✗ |  | `"1970-01-01T00:00:00"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.assignments.update(
    assignee=123, assignment_id="string", example=123, project_id="string"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.assignments.update(
    assignee=123, assignment_id="string", example=123, project_id="string"
)

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

