# fp

## Module Functions
### DELETE /v1/fp/revert/ <a name="revert"></a>



**API Endpoint**: `DELETE /v1/fp/revert/`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.fp.revert()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.fp.revert()

```

### GET /v1/fp/fetch/ <a name="fetch_list"></a>



**API Endpoint**: `GET /v1/fp/fetch/`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.fp.fetch_list()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.fp.fetch_list()

```

### GET /v1/fp/load/ <a name="load_list"></a>

Expect the upload ID to be provided with the 'id' parameter
This may be either an upload_id that is stored in the StoredUpload
table or it may be the path to a file (relative to the fixed upload
directory specified by the DJANGO_DRF_FILEPOND_FILE_STORE_PATH
setting parameter).

**API Endpoint**: `GET /v1/fp/load/`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.fp.load_list()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.fp.load_list()

```

### GET /v1/fp/restore/ <a name="restore_list"></a>



**API Endpoint**: `GET /v1/fp/restore/`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.fp.restore_list()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.fp.restore_list()

```

### PATCH /v1/fp/patch/{chunk_id} <a name="patch"></a>

This view handles a PATCH request containing a file chunk as part of the
filepond chunked upload support. The chunk will relate to an existing
chunked upload configuration created when a new chunked upload request
was made to the ProcessView.

**API Endpoint**: `PATCH /v1/fp/patch/{chunk_id}`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `chunk_id` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.fp.patch(chunk_id="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.fp.patch(chunk_id="string")

```

### POST /v1/fp/process/ <a name="process"></a>

This view receives an uploaded file from the filepond client. It
stores the file in a temporary location and generates a unique ID which
it associates with the temporary upload. The unique ID is returned to
the client. If and when the parent form is finally submitted, the unique
ID is provided and the file is then moved from the temporary store into
permanent storage in line with the requirements of the parent application.

**API Endpoint**: `POST /v1/fp/process/`

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.fp.process()

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.fp.process()

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

