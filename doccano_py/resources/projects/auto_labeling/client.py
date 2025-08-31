from doccano_py.resources.projects.auto_labeling.configs import (
    AsyncConfigsClient,
    ConfigsClient,
)
from doccano_py.resources.projects.auto_labeling.label_extractor_testing import (
    AsyncLabelExtractorTestingClient,
    LabelExtractorTestingClient,
)
from doccano_py.resources.projects.auto_labeling.label_mapper_testing import (
    AsyncLabelMapperTestingClient,
    LabelMapperTestingClient,
)
from doccano_py.resources.projects.auto_labeling.request_testing import (
    AsyncRequestTestingClient,
    RequestTestingClient,
)
from doccano_py.resources.projects.auto_labeling.templates import (
    AsyncTemplatesClient,
    TemplatesClient,
)
from make_api_request import AsyncBaseClient, SyncBaseClient


class AutoLabelingClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.configs = ConfigsClient(base_client=self._base_client)
        self.templates = TemplatesClient(base_client=self._base_client)
        self.label_extractor_testing = LabelExtractorTestingClient(
            base_client=self._base_client
        )
        self.label_mapper_testing = LabelMapperTestingClient(
            base_client=self._base_client
        )
        self.request_testing = RequestTestingClient(base_client=self._base_client)


class AsyncAutoLabelingClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.configs = AsyncConfigsClient(base_client=self._base_client)
        self.templates = AsyncTemplatesClient(base_client=self._base_client)
        self.label_extractor_testing = AsyncLabelExtractorTestingClient(
            base_client=self._base_client
        )
        self.label_mapper_testing = AsyncLabelMapperTestingClient(
            base_client=self._base_client
        )
        self.request_testing = AsyncRequestTestingClient(base_client=self._base_client)
