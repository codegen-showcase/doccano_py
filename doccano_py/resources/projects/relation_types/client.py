import httpx
import typing
import typing_extensions

from doccano_py.types import params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)


class RelationTypesClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def bulk_delete(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/relation-types

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.relation_types.bulk_delete(project_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/relation-types",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def delete(
        self,
        *,
        label_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/relation-types/{label_id}

        Args:
            label_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.relation_types.delete(label_id="string", project_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/relation-types/{label_id}",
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


        GET /v1/projects/{project_id}/relation-types

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.relation_types.list(project_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/relation-types",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        label_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/relation-types/{label_id}

        Args:
            label_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.relation_types.get(label_id="string", project_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/relation-types/{label_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        label_id: str,
        project_id: str,
        text: str,
        background_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        prefix_key: typing.Union[
            typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        suffix_key: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "0",
                    "1",
                    "2",
                    "3",
                    "4",
                    "5",
                    "6",
                    "7",
                    "8",
                    "9",
                    "a",
                    "b",
                    "c",
                    "d",
                    "e",
                    "f",
                    "g",
                    "h",
                    "i",
                    "j",
                    "k",
                    "l",
                    "m",
                    "n",
                    "o",
                    "p",
                    "q",
                    "r",
                    "s",
                    "t",
                    "u",
                    "v",
                    "w",
                    "x",
                    "y",
                    "z",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        text_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/relation-types/{label_id}

        Args:
            background_color: str
            id: int
            prefix_key: typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]]
            suffix_key: typing.Optional[typing_extensions.Literal["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]]
            text_color: str
            label_id: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.relation_types.patch(
            label_id="string", project_id="string", text="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "background_color": background_color,
                "id": id,
                "prefix_key": prefix_key,
                "suffix_key": suffix_key,
                "text_color": text_color,
                "text": text,
            },
            dump_with=params._SerializerRelationType,
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/relation-types/{label_id}",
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
        background_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        prefix_key: typing.Union[
            typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        suffix_key: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "0",
                    "1",
                    "2",
                    "3",
                    "4",
                    "5",
                    "6",
                    "7",
                    "8",
                    "9",
                    "a",
                    "b",
                    "c",
                    "d",
                    "e",
                    "f",
                    "g",
                    "h",
                    "i",
                    "j",
                    "k",
                    "l",
                    "m",
                    "n",
                    "o",
                    "p",
                    "q",
                    "r",
                    "s",
                    "t",
                    "u",
                    "v",
                    "w",
                    "x",
                    "y",
                    "z",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        text_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/relation-types

        Args:
            background_color: str
            id: int
            prefix_key: typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]]
            suffix_key: typing.Optional[typing_extensions.Literal["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]]
            text_color: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.relation_types.create(project_id="string", text="string")
        ```
        """
        _json = to_encodable(
            item={
                "background_color": background_color,
                "id": id,
                "prefix_key": prefix_key,
                "suffix_key": suffix_key,
                "text_color": text_color,
                "text": text,
            },
            dump_with=params._SerializerRelationType,
        )
        return self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/relation-types",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def update(
        self,
        *,
        label_id: str,
        project_id: str,
        text: str,
        background_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        prefix_key: typing.Union[
            typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        suffix_key: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "0",
                    "1",
                    "2",
                    "3",
                    "4",
                    "5",
                    "6",
                    "7",
                    "8",
                    "9",
                    "a",
                    "b",
                    "c",
                    "d",
                    "e",
                    "f",
                    "g",
                    "h",
                    "i",
                    "j",
                    "k",
                    "l",
                    "m",
                    "n",
                    "o",
                    "p",
                    "q",
                    "r",
                    "s",
                    "t",
                    "u",
                    "v",
                    "w",
                    "x",
                    "y",
                    "z",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        text_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/relation-types/{label_id}

        Args:
            background_color: str
            id: int
            prefix_key: typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]]
            suffix_key: typing.Optional[typing_extensions.Literal["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]]
            text_color: str
            label_id: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.relation_types.update(
            label_id="string", project_id="string", text="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "background_color": background_color,
                "id": id,
                "prefix_key": prefix_key,
                "suffix_key": suffix_key,
                "text_color": text_color,
                "text": text,
            },
            dump_with=params._SerializerRelationType,
        )
        return self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/relation-types/{label_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncRelationTypesClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def bulk_delete(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/relation-types

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.relation_types.bulk_delete(project_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/relation-types",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def delete(
        self,
        *,
        label_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/relation-types/{label_id}

        Args:
            label_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.relation_types.delete(
            label_id="string", project_id="string"
        )
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/relation-types/{label_id}",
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


        GET /v1/projects/{project_id}/relation-types

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.relation_types.list(project_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/relation-types",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        label_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/relation-types/{label_id}

        Args:
            label_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.relation_types.get(label_id="string", project_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/relation-types/{label_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        label_id: str,
        project_id: str,
        text: str,
        background_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        prefix_key: typing.Union[
            typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        suffix_key: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "0",
                    "1",
                    "2",
                    "3",
                    "4",
                    "5",
                    "6",
                    "7",
                    "8",
                    "9",
                    "a",
                    "b",
                    "c",
                    "d",
                    "e",
                    "f",
                    "g",
                    "h",
                    "i",
                    "j",
                    "k",
                    "l",
                    "m",
                    "n",
                    "o",
                    "p",
                    "q",
                    "r",
                    "s",
                    "t",
                    "u",
                    "v",
                    "w",
                    "x",
                    "y",
                    "z",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        text_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/relation-types/{label_id}

        Args:
            background_color: str
            id: int
            prefix_key: typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]]
            suffix_key: typing.Optional[typing_extensions.Literal["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]]
            text_color: str
            label_id: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.relation_types.patch(
            label_id="string", project_id="string", text="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "background_color": background_color,
                "id": id,
                "prefix_key": prefix_key,
                "suffix_key": suffix_key,
                "text_color": text_color,
                "text": text,
            },
            dump_with=params._SerializerRelationType,
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/relation-types/{label_id}",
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
        background_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        prefix_key: typing.Union[
            typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        suffix_key: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "0",
                    "1",
                    "2",
                    "3",
                    "4",
                    "5",
                    "6",
                    "7",
                    "8",
                    "9",
                    "a",
                    "b",
                    "c",
                    "d",
                    "e",
                    "f",
                    "g",
                    "h",
                    "i",
                    "j",
                    "k",
                    "l",
                    "m",
                    "n",
                    "o",
                    "p",
                    "q",
                    "r",
                    "s",
                    "t",
                    "u",
                    "v",
                    "w",
                    "x",
                    "y",
                    "z",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        text_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/relation-types

        Args:
            background_color: str
            id: int
            prefix_key: typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]]
            suffix_key: typing.Optional[typing_extensions.Literal["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]]
            text_color: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.relation_types.create(project_id="string", text="string")
        ```
        """
        _json = to_encodable(
            item={
                "background_color": background_color,
                "id": id,
                "prefix_key": prefix_key,
                "suffix_key": suffix_key,
                "text_color": text_color,
                "text": text,
            },
            dump_with=params._SerializerRelationType,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/relation-types",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def update(
        self,
        *,
        label_id: str,
        project_id: str,
        text: str,
        background_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        prefix_key: typing.Union[
            typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        suffix_key: typing.Union[
            typing.Optional[
                typing_extensions.Literal[
                    "0",
                    "1",
                    "2",
                    "3",
                    "4",
                    "5",
                    "6",
                    "7",
                    "8",
                    "9",
                    "a",
                    "b",
                    "c",
                    "d",
                    "e",
                    "f",
                    "g",
                    "h",
                    "i",
                    "j",
                    "k",
                    "l",
                    "m",
                    "n",
                    "o",
                    "p",
                    "q",
                    "r",
                    "s",
                    "t",
                    "u",
                    "v",
                    "w",
                    "x",
                    "y",
                    "z",
                ]
            ],
            type_utils.NotGiven,
        ] = type_utils.NOT_GIVEN,
        text_color: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/relation-types/{label_id}

        Args:
            background_color: str
            id: int
            prefix_key: typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]]
            suffix_key: typing.Optional[typing_extensions.Literal["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]]
            text_color: str
            label_id: str
            project_id: str
            text: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.relation_types.update(
            label_id="string", project_id="string", text="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "background_color": background_color,
                "id": id,
                "prefix_key": prefix_key,
                "suffix_key": suffix_key,
                "text_color": text_color,
                "text": text,
            },
            dump_with=params._SerializerRelationType,
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/relation-types/{label_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
