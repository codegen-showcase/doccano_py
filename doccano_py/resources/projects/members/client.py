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


class MembersClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def delete(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/members

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.members.delete(project_id="string")
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/members",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def list(
        self,
        *,
        project_id: str,
        user: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/members

        Args:
            user:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.members.list(project_id="string")
        ```
        """
        _query: QueryParams = {}
        if not isinstance(user, type_utils.NotGiven):
            encode_query_param(
                _query,
                "user",
                to_encodable(item=user, dump_with=str),
                style="form",
                explode=True,
            )
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/members",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        member_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/members/{member_id}

        Args:
            member_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.members.get(member_id="string", project_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/members/{member_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        member_id: str,
        project_id: str,
        role: int,
        user: int,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rolename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/members/{member_id}

        Args:
            id: int
            rolename: str
            username: str
            member_id: str
            project_id: str
            role: int
            user: int
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.members.patch(
            member_id="string", project_id="string", role=123, user=123
        )
        ```
        """
        _json = to_encodable(
            item={
                "id": id,
                "rolename": rolename,
                "username": username,
                "role": role,
                "user": user,
            },
            dump_with=params._SerializerMember,
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/members/{member_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        project_id: str,
        role: int,
        user: int,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rolename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/members

        Args:
            id: int
            rolename: str
            username: str
            project_id: str
            role: int
            user: int
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.members.create(project_id="string", role=123, user=123)
        ```
        """
        _json = to_encodable(
            item={
                "id": id,
                "rolename": rolename,
                "username": username,
                "role": role,
                "user": user,
            },
            dump_with=params._SerializerMember,
        )
        return self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/members",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def update(
        self,
        *,
        member_id: str,
        project_id: str,
        role: int,
        user: int,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rolename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/members/{member_id}

        Args:
            id: int
            rolename: str
            username: str
            member_id: str
            project_id: str
            role: int
            user: int
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.members.update(
            member_id="string", project_id="string", role=123, user=123
        )
        ```
        """
        _json = to_encodable(
            item={
                "id": id,
                "rolename": rolename,
                "username": username,
                "role": role,
                "user": user,
            },
            dump_with=params._SerializerMember,
        )
        return self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/members/{member_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncMembersClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def delete(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/members

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.members.delete(project_id="string")
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/members",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def list(
        self,
        *,
        project_id: str,
        user: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/members

        Args:
            user:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.members.list(project_id="string")
        ```
        """
        _query: QueryParams = {}
        if not isinstance(user, type_utils.NotGiven):
            encode_query_param(
                _query,
                "user",
                to_encodable(item=user, dump_with=str),
                style="form",
                explode=True,
            )
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/members",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        member_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/members/{member_id}

        Args:
            member_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.members.get(member_id="string", project_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/members/{member_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        member_id: str,
        project_id: str,
        role: int,
        user: int,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rolename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/members/{member_id}

        Args:
            id: int
            rolename: str
            username: str
            member_id: str
            project_id: str
            role: int
            user: int
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.members.patch(
            member_id="string", project_id="string", role=123, user=123
        )
        ```
        """
        _json = to_encodable(
            item={
                "id": id,
                "rolename": rolename,
                "username": username,
                "role": role,
                "user": user,
            },
            dump_with=params._SerializerMember,
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/members/{member_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        project_id: str,
        role: int,
        user: int,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rolename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/members

        Args:
            id: int
            rolename: str
            username: str
            project_id: str
            role: int
            user: int
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.members.create(project_id="string", role=123, user=123)
        ```
        """
        _json = to_encodable(
            item={
                "id": id,
                "rolename": rolename,
                "username": username,
                "role": role,
                "user": user,
            },
            dump_with=params._SerializerMember,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/members",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def update(
        self,
        *,
        member_id: str,
        project_id: str,
        role: int,
        user: int,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        rolename: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/members/{member_id}

        Args:
            id: int
            rolename: str
            username: str
            member_id: str
            project_id: str
            role: int
            user: int
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.members.update(
            member_id="string", project_id="string", role=123, user=123
        )
        ```
        """
        _json = to_encodable(
            item={
                "id": id,
                "rolename": rolename,
                "username": username,
                "role": role,
                "user": user,
            },
            dump_with=params._SerializerMember,
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/members/{member_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
