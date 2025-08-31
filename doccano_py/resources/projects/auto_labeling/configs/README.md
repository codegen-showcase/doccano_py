# projects_auto_labeling_configs

## Module Functions
### DELETE /v1/projects/{project_id}/auto-labeling/configs/{config_id} <a name="delete"></a>



**API Endpoint**: `DELETE /v1/projects/{project_id}/auto-labeling/configs/{config_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `config_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.auto_labeling.configs.delete(
    config_id="string", project_id="string"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.auto_labeling.configs.delete(
    config_id="string", project_id="string"
)

```

### GET /v1/projects/{project_id}/auto-labeling/configs <a name="list"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/auto-labeling/configs`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.auto_labeling.configs.list(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.auto_labeling.configs.list(project_id="string")

```

### GET /v1/projects/{project_id}/auto-labeling/configs/{config_id} <a name="get"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/auto-labeling/configs/{config_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `config_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.auto_labeling.configs.get(config_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.auto_labeling.configs.get(
    config_id="string", project_id="string"
)

```

### PATCH /v1/projects/{project_id}/auto-labeling/configs/{config_id} <a name="patch"></a>



**API Endpoint**: `PATCH /v1/projects/{project_id}/auto-labeling/configs/{config_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `config_id` | ✓ |  | `"string"` |
| `model_name` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `task_type` | ✓ |  | `"Category"` |
| `default` | ✗ |  | `True` |
| `id` | ✗ |  | `123` |
| `label_mapping` | ✗ |  | `{}` |
| `model_attrs` | ✗ |  | `{}` |
| `template` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.auto_labeling.configs.patch(
    config_id="string", model_name="string", project_id="string", task_type="Category"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.auto_labeling.configs.patch(
    config_id="string", model_name="string", project_id="string", task_type="Category"
)

```

### POST /v1/projects/{project_id}/auto-labeling/configs <a name="create"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/auto-labeling/configs`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `model_name` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `task_type` | ✓ |  | `"Category"` |
| `default` | ✗ |  | `True` |
| `id` | ✗ |  | `123` |
| `label_mapping` | ✗ |  | `{}` |
| `model_attrs` | ✗ |  | `{}` |
| `template` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.auto_labeling.configs.create(
    model_name="string", project_id="string", task_type="Category"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.auto_labeling.configs.create(
    model_name="string", project_id="string", task_type="Category"
)

```

### PUT /v1/projects/{project_id}/auto-labeling/configs/{config_id} <a name="update"></a>



**API Endpoint**: `PUT /v1/projects/{project_id}/auto-labeling/configs/{config_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `config_id` | ✓ |  | `"string"` |
| `model_name` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `task_type` | ✓ |  | `"Category"` |
| `default` | ✗ |  | `True` |
| `id` | ✗ |  | `123` |
| `label_mapping` | ✗ |  | `{}` |
| `model_attrs` | ✗ |  | `{}` |
| `template` | ✗ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.auto_labeling.configs.update(
    config_id="string", model_name="string", project_id="string", task_type="Category"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.auto_labeling.configs.update(
    config_id="string", model_name="string", project_id="string", task_type="Category"
)

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

