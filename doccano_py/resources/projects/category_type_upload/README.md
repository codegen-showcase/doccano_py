# projects_category_type_upload

## Module Functions
### POST /v1/projects/{project_id}/category-type-upload <a name="create"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/category-type-upload`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.category_type_upload.create(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.category_type_upload.create(project_id="string")

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

