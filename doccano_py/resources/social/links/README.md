# social_links

## Module Functions
### GET /v1/social/links/ <a name="list"></a>



**API Endpoint**: `GET /v1/social/links/`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.social.links.list()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.social.links.list()

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

