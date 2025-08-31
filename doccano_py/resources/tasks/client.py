from doccano_py.resources.tasks.status import AsyncStatusClient, StatusClient
from make_api_request import AsyncBaseClient, SyncBaseClient


class TasksClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.status = StatusClient(base_client=self._base_client)


class AsyncTasksClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.status = AsyncStatusClient(base_client=self._base_client)
