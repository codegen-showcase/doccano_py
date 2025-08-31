import httpx
import typing

from doccano_py.resources.projects.examples.states import (
    AsyncStatesClient,
    StatesClient,
)
from doccano_py.types import params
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


class ExamplesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.states = StatesClient(base_client=self._base_client)

    def bulk_delete(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/examples

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.examples.bulk_delete(project_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/examples",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def delete(
        self,
        *,
        example_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/examples/{example_id}

        Args:
            example_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.examples.delete(example_id="string", project_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/examples/{example_id}",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def list(
        self,
        *,
        project_id: str,
        confirmed: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        label: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ordering: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        project: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        q: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        text: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        updated_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/examples

        Args:
            confirmed:
            created_at:
            label:
            limit: Number of results to return per page.
            offset: The initial index from which to return the results.
            ordering: Which field to use when ordering the results.
            project:
            q: A search term.
            text:
            updated_at:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.examples.list(project_id="string")
        ```
        """
        _query: QueryParams = {}
        if not isinstance(confirmed, type_utils.NotGiven):
            encode_query_param(
                _query,
                "confirmed",
                to_encodable(item=confirmed, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(created_at, type_utils.NotGiven):
            encode_query_param(
                _query,
                "created_at",
                to_encodable(item=created_at, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(label, type_utils.NotGiven):
            encode_query_param(
                _query,
                "label",
                to_encodable(item=label, dump_with=str),
                style="form",
                explode=True,
            )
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
        if not isinstance(project, type_utils.NotGiven):
            encode_query_param(
                _query,
                "project",
                to_encodable(item=project, dump_with=str),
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
        if not isinstance(text, type_utils.NotGiven):
            encode_query_param(
                _query,
                "text",
                to_encodable(item=text, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(updated_at, type_utils.NotGiven):
            encode_query_param(
                _query,
                "updated_at",
                to_encodable(item=updated_at, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/examples",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        example_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/examples/{example_id}

        Args:
            example_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.examples.get(example_id="string", project_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/examples/{example_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        example_id: str,
        project_id: str,
        annotation_approver: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        assignments: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        comment_count: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        filename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        is_confirmed: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        meta: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        score: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        text: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        upload_name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/examples/{example_id}

        Args:
            annotation_approver: str
            assignments: str
            comment_count: str
            filename: str
            id: int
            is_confirmed: str
            meta: typing.Dict[str, typing.Any]
            score: float
            text: typing.Optional[str]
            upload_name: str
            example_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.examples.patch(example_id="string", project_id="string")
        ```
        """
        _json = to_encodable(
            item={
                "annotation_approver": annotation_approver,
                "assignments": assignments,
                "comment_count": comment_count,
                "filename": filename,
                "id": id,
                "is_confirmed": is_confirmed,
                "meta": meta,
                "score": score,
                "text": text,
                "upload_name": upload_name,
            },
            dump_with=params._SerializerExample,
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/examples/{example_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        project_id: str,
        annotation_approver: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        assignments: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        comment_count: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        filename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        is_confirmed: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        meta: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        score: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        text: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        upload_name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/examples

        Args:
            annotation_approver: str
            assignments: str
            comment_count: str
            filename: str
            id: int
            is_confirmed: str
            meta: typing.Dict[str, typing.Any]
            score: float
            text: typing.Optional[str]
            upload_name: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.examples.create(project_id="string")
        ```
        """
        _json = to_encodable(
            item={
                "annotation_approver": annotation_approver,
                "assignments": assignments,
                "comment_count": comment_count,
                "filename": filename,
                "id": id,
                "is_confirmed": is_confirmed,
                "meta": meta,
                "score": score,
                "text": text,
                "upload_name": upload_name,
            },
            dump_with=params._SerializerExample,
        )
        return self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/examples",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def update(
        self,
        *,
        example_id: str,
        project_id: str,
        annotation_approver: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        assignments: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        comment_count: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        filename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        is_confirmed: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        meta: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        score: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        text: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        upload_name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/examples/{example_id}

        Args:
            annotation_approver: str
            assignments: str
            comment_count: str
            filename: str
            id: int
            is_confirmed: str
            meta: typing.Dict[str, typing.Any]
            score: float
            text: typing.Optional[str]
            upload_name: str
            example_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.examples.update(example_id="string", project_id="string")
        ```
        """
        _json = to_encodable(
            item={
                "annotation_approver": annotation_approver,
                "assignments": assignments,
                "comment_count": comment_count,
                "filename": filename,
                "id": id,
                "is_confirmed": is_confirmed,
                "meta": meta,
                "score": score,
                "text": text,
                "upload_name": upload_name,
            },
            dump_with=params._SerializerExample,
        )
        return self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/examples/{example_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncExamplesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.states = AsyncStatesClient(base_client=self._base_client)

    async def bulk_delete(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/examples

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.examples.bulk_delete(project_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/examples",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def delete(
        self,
        *,
        example_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/examples/{example_id}

        Args:
            example_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.examples.delete(example_id="string", project_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/examples/{example_id}",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def list(
        self,
        *,
        project_id: str,
        confirmed: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        label: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ordering: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        project: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        q: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        text: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        updated_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/examples

        Args:
            confirmed:
            created_at:
            label:
            limit: Number of results to return per page.
            offset: The initial index from which to return the results.
            ordering: Which field to use when ordering the results.
            project:
            q: A search term.
            text:
            updated_at:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.examples.list(project_id="string")
        ```
        """
        _query: QueryParams = {}
        if not isinstance(confirmed, type_utils.NotGiven):
            encode_query_param(
                _query,
                "confirmed",
                to_encodable(item=confirmed, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(created_at, type_utils.NotGiven):
            encode_query_param(
                _query,
                "created_at",
                to_encodable(item=created_at, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(label, type_utils.NotGiven):
            encode_query_param(
                _query,
                "label",
                to_encodable(item=label, dump_with=str),
                style="form",
                explode=True,
            )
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
        if not isinstance(project, type_utils.NotGiven):
            encode_query_param(
                _query,
                "project",
                to_encodable(item=project, dump_with=str),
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
        if not isinstance(text, type_utils.NotGiven):
            encode_query_param(
                _query,
                "text",
                to_encodable(item=text, dump_with=str),
                style="form",
                explode=True,
            )
        if not isinstance(updated_at, type_utils.NotGiven):
            encode_query_param(
                _query,
                "updated_at",
                to_encodable(item=updated_at, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/examples",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        example_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/examples/{example_id}

        Args:
            example_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.examples.get(example_id="string", project_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/examples/{example_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        example_id: str,
        project_id: str,
        annotation_approver: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        assignments: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        comment_count: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        filename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        is_confirmed: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        meta: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        score: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        text: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        upload_name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/examples/{example_id}

        Args:
            annotation_approver: str
            assignments: str
            comment_count: str
            filename: str
            id: int
            is_confirmed: str
            meta: typing.Dict[str, typing.Any]
            score: float
            text: typing.Optional[str]
            upload_name: str
            example_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.examples.patch(example_id="string", project_id="string")
        ```
        """
        _json = to_encodable(
            item={
                "annotation_approver": annotation_approver,
                "assignments": assignments,
                "comment_count": comment_count,
                "filename": filename,
                "id": id,
                "is_confirmed": is_confirmed,
                "meta": meta,
                "score": score,
                "text": text,
                "upload_name": upload_name,
            },
            dump_with=params._SerializerExample,
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/examples/{example_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        project_id: str,
        annotation_approver: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        assignments: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        comment_count: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        filename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        is_confirmed: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        meta: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        score: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        text: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        upload_name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/examples

        Args:
            annotation_approver: str
            assignments: str
            comment_count: str
            filename: str
            id: int
            is_confirmed: str
            meta: typing.Dict[str, typing.Any]
            score: float
            text: typing.Optional[str]
            upload_name: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.examples.create(project_id="string")
        ```
        """
        _json = to_encodable(
            item={
                "annotation_approver": annotation_approver,
                "assignments": assignments,
                "comment_count": comment_count,
                "filename": filename,
                "id": id,
                "is_confirmed": is_confirmed,
                "meta": meta,
                "score": score,
                "text": text,
                "upload_name": upload_name,
            },
            dump_with=params._SerializerExample,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/examples",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def update(
        self,
        *,
        example_id: str,
        project_id: str,
        annotation_approver: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        assignments: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        comment_count: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        filename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        is_confirmed: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        meta: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        score: typing.Union[
            typing.Optional[float], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        text: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        upload_name: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/examples/{example_id}

        Args:
            annotation_approver: str
            assignments: str
            comment_count: str
            filename: str
            id: int
            is_confirmed: str
            meta: typing.Dict[str, typing.Any]
            score: float
            text: typing.Optional[str]
            upload_name: str
            example_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.examples.update(example_id="string", project_id="string")
        ```
        """
        _json = to_encodable(
            item={
                "annotation_approver": annotation_approver,
                "assignments": assignments,
                "comment_count": comment_count,
                "filename": filename,
                "id": id,
                "is_confirmed": is_confirmed,
                "meta": meta,
                "score": score,
                "text": text,
                "upload_name": upload_name,
            },
            dump_with=params._SerializerExample,
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/examples/{example_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
