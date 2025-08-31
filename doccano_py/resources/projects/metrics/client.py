from doccano_py.resources.projects.metrics.category_distribution import (
    AsyncCategoryDistributionClient,
    CategoryDistributionClient,
)
from doccano_py.resources.projects.metrics.member_progress import (
    AsyncMemberProgressClient,
    MemberProgressClient,
)
from doccano_py.resources.projects.metrics.progress import (
    AsyncProgressClient,
    ProgressClient,
)
from doccano_py.resources.projects.metrics.relation_distribution import (
    AsyncRelationDistributionClient,
    RelationDistributionClient,
)
from doccano_py.resources.projects.metrics.span_distribution import (
    AsyncSpanDistributionClient,
    SpanDistributionClient,
)
from make_api_request import AsyncBaseClient, SyncBaseClient


class MetricsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.category_distribution = CategoryDistributionClient(
            base_client=self._base_client
        )
        self.member_progress = MemberProgressClient(base_client=self._base_client)
        self.progress = ProgressClient(base_client=self._base_client)
        self.relation_distribution = RelationDistributionClient(
            base_client=self._base_client
        )
        self.span_distribution = SpanDistributionClient(base_client=self._base_client)


class AsyncMetricsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.category_distribution = AsyncCategoryDistributionClient(
            base_client=self._base_client
        )
        self.member_progress = AsyncMemberProgressClient(base_client=self._base_client)
        self.progress = AsyncProgressClient(base_client=self._base_client)
        self.relation_distribution = AsyncRelationDistributionClient(
            base_client=self._base_client
        )
        self.span_distribution = AsyncSpanDistributionClient(
            base_client=self._base_client
        )
