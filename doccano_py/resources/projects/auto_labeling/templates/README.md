# projects_auto_labeling_templates

## Module Functions
### GET /v1/projects/{project_id}/auto-labeling/templates <a name="list"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/auto-labeling/templates`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.auto_labeling.templates.list(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.auto_labeling.templates.list(project_id="string")

```

### GET /v1/projects/{project_id}/auto-labeling/templates/{option_name} <a name="get"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/auto-labeling/templates/{option_name}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `option_name` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.auto_labeling.templates.get(
    option_name="string", project_id="string"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.auto_labeling.templates.get(
    option_name="string", project_id="string"
)

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

