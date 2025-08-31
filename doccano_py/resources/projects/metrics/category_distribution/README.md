# projects_metrics_category_distribution

## Module Functions
### GET /v1/projects/{project_id}/metrics/category-distribution <a name="list"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/metrics/category-distribution`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.metrics.category_distribution.list(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.metrics.category_distribution.list(project_id="string")

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

