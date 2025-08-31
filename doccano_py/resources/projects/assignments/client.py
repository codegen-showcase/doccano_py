import httpx
import typing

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


class AssignmentsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def reset(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/assignments/reset

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.assignments.reset(project_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/assignments/reset",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def delete(
        self,
        *,
        assignment_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/assignments/{assignment_id}

        Args:
            assignment_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.assignments.delete(assignment_id="string", project_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/assignments/{assignment_id}",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def list(
        self,
        *,
        project_id: str,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ordering: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/assignments

        Args:
            limit: Number of results to return per page.
            offset: The initial index from which to return the results.
            ordering: Which field to use when ordering the results.
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.assignments.list(project_id="string")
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
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/assignments",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        assignment_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/assignments/{assignment_id}

        Args:
            assignment_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.assignments.get(assignment_id="string", project_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/assignments/{assignment_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        assignee: int,
        assignment_id: str,
        example: int,
        project_id: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        updated_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/assignments/{assignment_id}

        Args:
            created_at: str
            id: str
            updated_at: str
            assignee: int
            assignment_id: str
            example: int
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.assignments.patch(
            assignee=123, assignment_id="string", example=123, project_id="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "id": id,
                "updated_at": updated_at,
                "assignee": assignee,
                "example": example,
            },
            dump_with=params._SerializerAssignment,
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/assignments/{assignment_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        assignee: int,
        example: int,
        project_id: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        updated_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/assignments

        Args:
            created_at: str
            id: str
            updated_at: str
            assignee: int
            example: int
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.assignments.create(
            assignee=123, example=123, project_id="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "id": id,
                "updated_at": updated_at,
                "assignee": assignee,
                "example": example,
            },
            dump_with=params._SerializerAssignment,
        )
        return self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/assignments",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def bulk_assign(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/assignments/bulk_assign

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.assignments.bulk_assign(project_id="string")
        ```
        """
        return self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/assignments/bulk_assign",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def update(
        self,
        *,
        assignee: int,
        assignment_id: str,
        example: int,
        project_id: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        updated_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/assignments/{assignment_id}

        Args:
            created_at: str
            id: str
            updated_at: str
            assignee: int
            assignment_id: str
            example: int
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.assignments.update(
            assignee=123, assignment_id="string", example=123, project_id="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "id": id,
                "updated_at": updated_at,
                "assignee": assignee,
                "example": example,
            },
            dump_with=params._SerializerAssignment,
        )
        return self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/assignments/{assignment_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncAssignmentsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def reset(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/assignments/reset

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.assignments.reset(project_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/assignments/reset",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def delete(
        self,
        *,
        assignment_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/assignments/{assignment_id}

        Args:
            assignment_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.assignments.delete(
            assignment_id="string", project_id="string"
        )
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/assignments/{assignment_id}",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def list(
        self,
        *,
        project_id: str,
        limit: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        offset: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        ordering: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/assignments

        Args:
            limit: Number of results to return per page.
            offset: The initial index from which to return the results.
            ordering: Which field to use when ordering the results.
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.assignments.list(project_id="string")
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
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/assignments",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        assignment_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/assignments/{assignment_id}

        Args:
            assignment_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.assignments.get(
            assignment_id="string", project_id="string"
        )
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/assignments/{assignment_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        assignee: int,
        assignment_id: str,
        example: int,
        project_id: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        updated_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/assignments/{assignment_id}

        Args:
            created_at: str
            id: str
            updated_at: str
            assignee: int
            assignment_id: str
            example: int
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.assignments.patch(
            assignee=123, assignment_id="string", example=123, project_id="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "id": id,
                "updated_at": updated_at,
                "assignee": assignee,
                "example": example,
            },
            dump_with=params._SerializerAssignment,
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/assignments/{assignment_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        assignee: int,
        example: int,
        project_id: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        updated_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/assignments

        Args:
            created_at: str
            id: str
            updated_at: str
            assignee: int
            example: int
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.assignments.create(
            assignee=123, example=123, project_id="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "id": id,
                "updated_at": updated_at,
                "assignee": assignee,
                "example": example,
            },
            dump_with=params._SerializerAssignment,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/assignments",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def bulk_assign(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/assignments/bulk_assign

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.assignments.bulk_assign(project_id="string")
        ```
        """
        return await self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/assignments/bulk_assign",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def update(
        self,
        *,
        assignee: int,
        assignment_id: str,
        example: int,
        project_id: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        updated_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/assignments/{assignment_id}

        Args:
            created_at: str
            id: str
            updated_at: str
            assignee: int
            assignment_id: str
            example: int
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.assignments.update(
            assignee=123, assignment_id="string", example=123, project_id="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "id": id,
                "updated_at": updated_at,
                "assignee": assignee,
                "example": example,
            },
            dump_with=params._SerializerAssignment,
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/assignments/{assignment_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
