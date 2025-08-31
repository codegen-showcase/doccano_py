# auth_password

## Module Functions
### Calls Django Auth SetPasswordForm save method. <a name="change"></a>

Accepts the following POST parameters: new_password1, new_password2
Returns the success/fail message.

**API Endpoint**: `POST /v1/auth/password/change/`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `new_password1` | ✓ |  | `"string"` |
| `new_password2` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.auth.password.change(new_password1="string", new_password2="string")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.auth.password.change(new_password1="string", new_password2="string")

```

### Calls Django Auth PasswordResetForm save method. <a name="reset"></a>

Accepts the following POST parameters: email
Returns the success/fail message.

**API Endpoint**: `POST /v1/auth/password/reset/`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `email` | ✓ |  | `"mail@example.com"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.auth.password.reset(email="mail@example.com")

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.auth.password.reset(email="mail@example.com")

```

### Password reset e-mail link is confirmed, therefore
this resets the user's password. <a name="reset_confirm"></a>

Accepts the following POST parameters: token, uid,
    new_password1, new_password2
Returns the success/fail message.

**API Endpoint**: `POST /v1/auth/password/reset/confirm/`

#### Parameters

| Parameter | Required | Description | Example |
|-----------|:--------:|-------------|--------|
| `new_password1` | ✓ |  | `"string"` |
| `new_password2` | ✓ |  | `"string"` |
| `token` | ✓ |  | `"string"` |
| `uid` | ✓ |  | `"string"` |

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = client.auth.password.reset_confirm(
    new_password1="string", new_password2="string", token="string", uid="string"
)

```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
res = await client.auth.password.reset_confirm(
    new_password1="string", new_password2="string", token="string", uid="string"
)

```
<!-- CUSTOM DOCS START -->

<!-- CUSTOM DOCS END -->

