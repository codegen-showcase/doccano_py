from doccano_py.resources.social.complete.okta_oauth2 import (
    AsyncOktaOauth2Client,
    OktaOauth2Client,
)
from make_api_request import AsyncBaseClient, SyncBaseClient


class CompleteClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.okta_oauth2 = OktaOauth2Client(base_client=self._base_client)


class AsyncCompleteClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.okta_oauth2 = AsyncOktaOauth2Client(base_client=self._base_client)
