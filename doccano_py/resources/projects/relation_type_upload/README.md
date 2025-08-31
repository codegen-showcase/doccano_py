# projects_relation_type_upload

## Module Functions
### POST /v1/projects/{project_id}/relation-type-upload <a name="create"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/relation-type-upload`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `project_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.relation_type_upload.create(project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.relation_type_upload.create(project_id="string")

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

