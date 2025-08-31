import httpx
import typing

from doccano_py.resources.projects.assignments import (
    AssignmentsClient,
    AsyncAssignmentsClient,
)
from doccano_py.resources.projects.auto_labeling import (
    AsyncAutoLabelingClient,
    AutoLabelingClient,
)
from doccano_py.resources.projects.catalog import AsyncCatalogClient, CatalogClient
from doccano_py.resources.projects.category_type_upload import (
    AsyncCategoryTypeUploadClient,
    CategoryTypeUploadClient,
)
from doccano_py.resources.projects.category_types import (
    AsyncCategoryTypesClient,
    CategoryTypesClient,
)
from doccano_py.resources.projects.comments import AsyncCommentsClient, CommentsClient
from doccano_py.resources.projects.download import AsyncDownloadClient, DownloadClient
from doccano_py.resources.projects.download_format import (
    AsyncDownloadFormatClient,
    DownloadFormatClient,
)
from doccano_py.resources.projects.examples import AsyncExamplesClient, ExamplesClient
from doccano_py.resources.projects.members import AsyncMembersClient, MembersClient
from doccano_py.resources.projects.metrics import AsyncMetricsClient, MetricsClient
from doccano_py.resources.projects.my_role import AsyncMyRoleClient, MyRoleClient
from doccano_py.resources.projects.relation_type_upload import (
    AsyncRelationTypeUploadClient,
    RelationTypeUploadClient,
)
from doccano_py.resources.projects.relation_types import (
    AsyncRelationTypesClient,
    RelationTypesClient,
)
from doccano_py.resources.projects.span_type_upload import (
    AsyncSpanTypeUploadClient,
    SpanTypeUploadClient,
)
from doccano_py.resources.projects.span_types import (
    AsyncSpanTypesClient,
    SpanTypesClient,
)
from doccano_py.resources.projects.tags import AsyncTagsClient, TagsClient
from doccano_py.resources.projects.upload import AsyncUploadClient, UploadClient
from make_api_request import (
    AsyncBaseClient,
    QueryParams,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    encode_query_param,
    to_encodable,
    type_utils,
)


class ProjectsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.assignments = AssignmentsClient(base_client=self._base_client)
        self.auto_labeling = AutoLabelingClient(base_client=self._base_client)
        self.category_types = CategoryTypesClient(base_client=self._base_client)
        self.comments = CommentsClient(base_client=self._base_client)
        self.examples = ExamplesClient(base_client=self._base_client)
        self.members = MembersClient(base_client=self._base_client)
        self.relation_types = RelationTypesClient(base_client=self._base_client)
        self.span_types = SpanTypesClient(base_client=self._base_client)
        self.tags = TagsClient(base_client=self._base_client)
        self.catalog = CatalogClient(base_client=self._base_client)
        self.download = DownloadClient(base_client=self._base_client)
        self.download_format = DownloadFormatClient(base_client=self._base_client)
        self.metrics = MetricsClient(base_client=self._base_client)
        self.my_role = MyRoleClient(base_client=self._base_client)
        self.category_type_upload = CategoryTypeUploadClient(
            base_client=self._base_client
        )
        self.relation_type_upload = RelationTypeUploadClient(
            base_client=self._base_client
        )
        self.span_type_upload = SpanTypeUploadClient(base_client=self._base_client)
        self.upload = UploadClient(base_client=self._base_client)

    def bulk_delete(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        DELETE /v1/projects

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.bulk_delete()
        ```
        """
        self._base_client.request(
            method="DELETE",
            path="/v1/projects",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def delete(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.delete(project_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def list(
        self,
        *,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ordering: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        q: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects

        Args:
            limit: Number of results to return per page.
            offset: The initial index from which to return the results.
            ordering: Which field to use when ordering the results.
            q: A search term.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(offset, type_utils.NotGiven):
            encode_query_param(
                _query,
                "offset",
                to_encodable(item=offset, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(ordering, type_utils.NotGiven):
            encode_query_param(
                _query,
                "ordering",
                to_encodable(item=ordering, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(q, type_utils.NotGiven):
            encode_query_param(
                _query,
                "q",
                to_encodable(item=q, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path="/v1/projects",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.get(project_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        data: typing.Dict[str, typing.Any],
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}

        Args:
            data: typing.Dict[str, typing.Any]
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.patch(data={}, project_id="string")
        ```
        """
        _json = to_encodable(item=data, dump_with=typing.Dict[str, typing.Any])
        return self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        data: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects

        Args:
            data: typing.Dict[str, typing.Any]
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.create(data={})
        ```
        """
        _json = to_encodable(item=data, dump_with=typing.Dict[str, typing.Any])
        return self._base_client.request(
            method="POST",
            path="/v1/projects",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def clone(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/clone

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.clone(project_id="string")
        ```
        """
        return self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/clone",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def update(
        self,
        *,
        data: typing.Dict[str, typing.Any],
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}

        Args:
            data: typing.Dict[str, typing.Any]
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.update(data={}, project_id="string")
        ```
        """
        _json = to_encodable(item=data, dump_with=typing.Dict[str, typing.Any])
        return self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncProjectsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.assignments = AsyncAssignmentsClient(base_client=self._base_client)
        self.auto_labeling = AsyncAutoLabelingClient(base_client=self._base_client)
        self.category_types = AsyncCategoryTypesClient(base_client=self._base_client)
        self.comments = AsyncCommentsClient(base_client=self._base_client)
        self.examples = AsyncExamplesClient(base_client=self._base_client)
        self.members = AsyncMembersClient(base_client=self._base_client)
        self.relation_types = AsyncRelationTypesClient(base_client=self._base_client)
        self.span_types = AsyncSpanTypesClient(base_client=self._base_client)
        self.tags = AsyncTagsClient(base_client=self._base_client)
        self.catalog = AsyncCatalogClient(base_client=self._base_client)
        self.download = AsyncDownloadClient(base_client=self._base_client)
        self.download_format = AsyncDownloadFormatClient(base_client=self._base_client)
        self.metrics = AsyncMetricsClient(base_client=self._base_client)
        self.my_role = AsyncMyRoleClient(base_client=self._base_client)
        self.category_type_upload = AsyncCategoryTypeUploadClient(
            base_client=self._base_client
        )
        self.relation_type_upload = AsyncRelationTypeUploadClient(
            base_client=self._base_client
        )
        self.span_type_upload = AsyncSpanTypeUploadClient(base_client=self._base_client)
        self.upload = AsyncUploadClient(base_client=self._base_client)

    async def bulk_delete(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        DELETE /v1/projects

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.bulk_delete()
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path="/v1/projects",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def delete(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.delete(project_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def list(
        self,
        *,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ordering: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        q: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects

        Args:
            limit: Number of results to return per page.
            offset: The initial index from which to return the results.
            ordering: Which field to use when ordering the results.
            q: A search term.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.list()
        ```
        """
        _query: QueryParams = {}
        if not isinstance(limit, type_utils.NotGiven):
            encode_query_param(
                _query,
                "limit",
                to_encodable(item=limit, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(offset, type_utils.NotGiven):
            encode_query_param(
                _query,
                "offset",
                to_encodable(item=offset, dump_with=int),
                style="form",
                explode=True,
            )
        if not isinstance(ordering, type_utils.NotGiven):
            encode_query_param(
                _query,
                "ordering",
                to_encodable(item=ordering, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(q, type_utils.NotGiven):
            encode_query_param(
                _query,
                "q",
                to_encodable(item=q, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path="/v1/projects",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.get(project_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        data: typing.Dict[str, typing.Any],
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}

        Args:
            data: typing.Dict[str, typing.Any]
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.patch(data={}, project_id="string")
        ```
        """
        _json = to_encodable(item=data, dump_with=typing.Dict[str, typing.Any])
        return await self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        data: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects

        Args:
            data: typing.Dict[str, typing.Any]
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.create(data={})
        ```
        """
        _json = to_encodable(item=data, dump_with=typing.Dict[str, typing.Any])
        return await self._base_client.request(
            method="POST",
            path="/v1/projects",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def clone(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/clone

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.clone(project_id="string")
        ```
        """
        return await self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/clone",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def update(
        self,
        *,
        data: typing.Dict[str, typing.Any],
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}

        Args:
            data: typing.Dict[str, typing.Any]
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.update(data={}, project_id="string")
        ```
        """
        _json = to_encodable(item=data, dump_with=typing.Dict[str, typing.Any])
        return await self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
