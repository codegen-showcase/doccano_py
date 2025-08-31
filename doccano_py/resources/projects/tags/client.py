import httpx
import typing

from doccano_py.types import params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)


class TagsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def delete(
        self,
        *,
        project_id: str,
        tag_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/tags/{tag_id}

        Args:
            project_id: str
            tag_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.tags.delete(project_id="string", tag_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/tags/{tag_id}",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def list(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/tags

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.tags.list(project_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/tags",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        project_id: str,
        text: str,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        project: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/tags

        Args:
            id: int
            project: int
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.tags.create(project_id="string", text="string")
        ```
        """
        _json = to_encodable(
            item={"id": id, "project": project, "text": text},
            dump_with=params._SerializerTag,
        )
        return self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/tags",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncTagsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def delete(
        self,
        *,
        project_id: str,
        tag_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/tags/{tag_id}

        Args:
            project_id: str
            tag_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.tags.delete(project_id="string", tag_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/tags/{tag_id}",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def list(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/tags

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.tags.list(project_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/tags",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        project_id: str,
        text: str,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        project: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/tags

        Args:
            id: int
            project: int
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.tags.create(project_id="string", text="string")
        ```
        """
        _json = to_encodable(
            item={"id": id, "project": project, "text": text},
            dump_with=params._SerializerTag,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/tags",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
