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


class UsersClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self,
        *,
        q: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/users

        Args:
            q: A search term.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.users.list()
        ```
        """
        _query: QueryParams = {}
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
            path="/v1/users",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        password1: str,
        password2: str,
        username: str,
        email: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/users/create

        Args:
            email: str
            password1: str
            password2: str
            username: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.users.create(password1="string", password2="string", username="string")
        ```
        """
        _json = to_encodable(
            item={
                "email": email,
                "password1": password1,
                "password2": password2,
                "username": username,
            },
            dump_with=params._SerializerRegister,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/users/create",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncUsersClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self,
        *,
        q: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/users

        Args:
            q: A search term.
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.users.list()
        ```
        """
        _query: QueryParams = {}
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
            path="/v1/users",
            auth_names=["Basic"],
            query_params=_query,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        password1: str,
        password2: str,
        username: str,
        email: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/users/create

        Args:
            email: str
            password1: str
            password2: str
            username: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.users.create(
            password1="string", password2="string", username="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "email": email,
                "password1": password1,
                "password2": password2,
                "username": username,
            },
            dump_with=params._SerializerRegister,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/users/create",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
