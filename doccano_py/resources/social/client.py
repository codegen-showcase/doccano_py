from doccano_py.resources.social.complete import AsyncCompleteClient, CompleteClient
from doccano_py.resources.social.links import AsyncLinksClient, LinksClient
from make_api_request import AsyncBaseClient, SyncBaseClient


class SocialClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.links = LinksClient(base_client=self._base_client)
        self.complete = CompleteClient(base_client=self._base_client)


class AsyncSocialClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.links = AsyncLinksClient(base_client=self._base_client)
        self.complete = AsyncCompleteClient(base_client=self._base_client)
