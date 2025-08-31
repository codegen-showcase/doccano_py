import httpx
import typing

from doccano_py.environment import Environment, _get_base_url
from doccano_py.resources.auth import AsyncAuthClient, AuthClient
from doccano_py.resources.fp import AsyncFpClient, FpClient
from doccano_py.resources.me import AsyncMeClient, MeClient
from doccano_py.resources.projects import AsyncProjectsClient, ProjectsClient
from doccano_py.resources.roles import AsyncRolesClient, RolesClient
from doccano_py.resources.social import AsyncSocialClient, SocialClient
from doccano_py.resources.tasks import AsyncTasksClient, TasksClient
from doccano_py.resources.users import AsyncUsersClient, UsersClient
from make_api_request import AsyncBaseClient, AuthBasic, SyncBaseClient


class Client:
    def __init__(
        self,
        *,
        timeout: typing.Optional[float] = 60,
        httpx_client: typing.Optional[httpx.Client] = None,
        base_url: typing.Optional[str] = None,
        environment: Environment = Environment.NAMMU,
        username: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
    ):
        """Initialize root client"""
        self._base_client = SyncBaseClient(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            httpx_client=httpx.Client(timeout=timeout)
            if httpx_client is None
            else httpx_client,
            auths={"Basic": AuthBasic(username=username, password=password)},
        )
        self.fp = FpClient(base_client=self._base_client)
        self.projects = ProjectsClient(base_client=self._base_client)
        self.auth = AuthClient(base_client=self._base_client)
        self.me = MeClient(base_client=self._base_client)
        self.roles = RolesClient(base_client=self._base_client)
        self.social = SocialClient(base_client=self._base_client)
        self.tasks = TasksClient(base_client=self._base_client)
        self.users = UsersClient(base_client=self._base_client)


class AsyncClient:
    def __init__(
        self,
        *,
        timeout: typing.Optional[float] = 60,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        base_url: typing.Optional[str] = None,
        environment: Environment = Environment.NAMMU,
        username: typing.Optional[str] = None,
        password: typing.Optional[str] = None,
    ):
        """Initialize root client"""
        self._base_client = AsyncBaseClient(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            httpx_client=httpx.AsyncClient(timeout=timeout)
            if httpx_client is None
            else httpx_client,
            auths={"Basic": AuthBasic(username=username, password=password)},
        )
        self.fp = AsyncFpClient(base_client=self._base_client)
        self.projects = AsyncProjectsClient(base_client=self._base_client)
        self.auth = AsyncAuthClient(base_client=self._base_client)
        self.me = AsyncMeClient(base_client=self._base_client)
        self.roles = AsyncRolesClient(base_client=self._base_client)
        self.social = AsyncSocialClient(base_client=self._base_client)
        self.tasks = AsyncTasksClient(base_client=self._base_client)
        self.users = AsyncUsersClient(base_client=self._base_client)
