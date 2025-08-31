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


class CommentsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def bulk_delete(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/comments

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.comments.bulk_delete(project_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/comments",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def delete(
        self,
        *,
        comment_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/comments/{comment_id}

        Args:
            comment_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.comments.delete(comment_id="string", project_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/comments/{comment_id}",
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
        q: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/comments

        Args:
            limit: Number of results to return per page.
            offset: The initial index from which to return the results.
            ordering: Which field to use when ordering the results.
            q: A search term.
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.comments.list(project_id="string")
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
            path=f"/v1/projects/{project_id}/comments",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        comment_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/comments/{comment_id}

        Args:
            comment_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.comments.get(comment_id="string", project_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/comments/{comment_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        comment_id: str,
        project_id: str,
        text: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        example: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        user: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/comments/{comment_id}

        Args:
            created_at: str
            example: int
            id: int
            user: typing.Optional[int]
            username: str
            comment_id: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.comments.patch(
            comment_id="string", project_id="string", text="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "example": example,
                "id": id,
                "user": user,
                "username": username,
                "text": text,
            },
            dump_with=params._SerializerComment,
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/comments/{comment_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        project_id: str,
        text: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        example: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        user: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/comments

        Args:
            created_at: str
            example: int
            id: int
            user: typing.Optional[int]
            username: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.comments.create(project_id="string", text="string")
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "example": example,
                "id": id,
                "user": user,
                "username": username,
                "text": text,
            },
            dump_with=params._SerializerComment,
        )
        return self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/comments",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def update(
        self,
        *,
        comment_id: str,
        project_id: str,
        text: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        example: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        user: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/comments/{comment_id}

        Args:
            created_at: str
            example: int
            id: int
            user: typing.Optional[int]
            username: str
            comment_id: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.comments.update(
            comment_id="string", project_id="string", text="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "example": example,
                "id": id,
                "user": user,
                "username": username,
                "text": text,
            },
            dump_with=params._SerializerComment,
        )
        return self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/comments/{comment_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncCommentsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def bulk_delete(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/comments

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.comments.bulk_delete(project_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/comments",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def delete(
        self,
        *,
        comment_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/comments/{comment_id}

        Args:
            comment_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.comments.delete(comment_id="string", project_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/comments/{comment_id}",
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
        q: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/comments

        Args:
            limit: Number of results to return per page.
            offset: The initial index from which to return the results.
            ordering: Which field to use when ordering the results.
            q: A search term.
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.comments.list(project_id="string")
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
            path=f"/v1/projects/{project_id}/comments",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        comment_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/comments/{comment_id}

        Args:
            comment_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.comments.get(comment_id="string", project_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/comments/{comment_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        comment_id: str,
        project_id: str,
        text: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        example: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        user: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/comments/{comment_id}

        Args:
            created_at: str
            example: int
            id: int
            user: typing.Optional[int]
            username: str
            comment_id: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.comments.patch(
            comment_id="string", project_id="string", text="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "example": example,
                "id": id,
                "user": user,
                "username": username,
                "text": text,
            },
            dump_with=params._SerializerComment,
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/comments/{comment_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        project_id: str,
        text: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        example: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        user: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/comments

        Args:
            created_at: str
            example: int
            id: int
            user: typing.Optional[int]
            username: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.comments.create(project_id="string", text="string")
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "example": example,
                "id": id,
                "user": user,
                "username": username,
                "text": text,
            },
            dump_with=params._SerializerComment,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/comments",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def update(
        self,
        *,
        comment_id: str,
        project_id: str,
        text: str,
        created_at: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        example: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        user: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/comments/{comment_id}

        Args:
            created_at: str
            example: int
            id: int
            user: typing.Optional[int]
            username: str
            comment_id: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.comments.update(
            comment_id="string", project_id="string", text="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "created_at": created_at,
                "example": example,
                "id": id,
                "user": user,
                "username": username,
                "text": text,
            },
            dump_with=params._SerializerComment,
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/comments/{comment_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
