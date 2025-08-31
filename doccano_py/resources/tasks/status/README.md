# tasks_status

## Module Functions
### GET /v1/tasks/status/{task_id} <a name="get"></a>



**API Endpoint**: `GET /v1/tasks/status/{task_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `task_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.tasks.status.get(task_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.tasks.status.get(task_id="string")

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

