# projects_examples_states

## Module Functions
### GET /v1/projects/{project_id}/examples/{example_id}/states <a name="list"></a>



**API Endpoint**: `GET /v1/projects/{project_id}/examples/{example_id}/states`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `example_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `limit` | ✗ | Number of results to return per page. | `123` |
| `offset` | ✗ | The initial index from which to return the results. | `123` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.examples.states.list(example_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.examples.states.list(
    example_id="string", project_id="string"
)

```

### POST /v1/projects/{project_id}/examples/{example_id}/states <a name="create"></a>



**API Endpoint**: `POST /v1/projects/{project_id}/examples/{example_id}/states`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `example_id` | ✓ |  | `"string"` |
| `project_id` | ✓ |  | `"string"` |
| `confirmed_at` | ✗ |  | `"1970-01-01T00:00:00"` |
| `confirmed_by` | ✗ |  | `123` |
| `example` | ✗ |  | `123` |
| `id` | ✗ |  | `123` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.projects.examples.states.create(example_id="string", project_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.projects.examples.states.create(
    example_id="string", project_id="string"
)

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

