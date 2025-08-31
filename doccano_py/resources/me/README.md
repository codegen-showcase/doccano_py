# me

## Module Functions
### GET /v1/me <a name="list"></a>



**API Endpoint**: `GET /v1/me`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.me.list()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.me.list()

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

