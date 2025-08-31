import httpx
import typing

from doccano_py.resources.auth.password import AsyncPasswordClient, PasswordClient
from doccano_py.resources.auth.user import AsyncUserClient, UserClient
from doccano_py.types import params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
    type_utils,
)


class AuthClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client
        self.user = UserClient(base_client=self._base_client)
        self.password = PasswordClient(base_client=self._base_client)

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        Calls Django logout method and delete the Token object
        assigned to the current User object.

        Accepts/Returns nothing.

        GET /v1/auth/logout/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.auth.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/v1/auth/logout/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def login(
        self,
        *,
        password: str,
        email: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """
        Check the credentials and return the REST Token
        if the credentials are valid and authenticated.
        Calls Django Auth login method to register User ID
        in Django session framework

        Accept the following POST parameters: username, password
        Return the REST Framework Token Object's key.

        POST /v1/auth/login/

        Args:
            email: str
            username: str
            password: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.auth.login(password="string")
        ```
        """
        _json = to_encodable(
            item={"email": email, "username": username, "password": password},
            dump_with=params._SerializerLogin,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/auth/login/",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def logout(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        Calls Django logout method and delete the Token object
        assigned to the current User object.

        Accepts/Returns nothing.

        POST /v1/auth/logout/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.auth.logout()
        ```
        """
        return self._base_client.request(
            method="POST",
            path="/v1/auth/logout/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncAuthClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client
        self.user = AsyncUserClient(base_client=self._base_client)
        self.password = AsyncPasswordClient(base_client=self._base_client)

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        Calls Django logout method and delete the Token object
        assigned to the current User object.

        Accepts/Returns nothing.

        GET /v1/auth/logout/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.auth.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/v1/auth/logout/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def login(
        self,
        *,
        password: str,
        email: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        username: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """
        Check the credentials and return the REST Token
        if the credentials are valid and authenticated.
        Calls Django Auth login method to register User ID
        in Django session framework

        Accept the following POST parameters: username, password
        Return the REST Framework Token Object's key.

        POST /v1/auth/login/

        Args:
            email: str
            username: str
            password: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.auth.login(password="string")
        ```
        """
        _json = to_encodable(
            item={"email": email, "username": username, "password": password},
            dump_with=params._SerializerLogin,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/auth/login/",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def logout(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        Calls Django logout method and delete the Token object
        assigned to the current User object.

        Accepts/Returns nothing.

        POST /v1/auth/logout/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.auth.logout()
        ```
        """
        return await self._base_client.request(
            method="POST",
            path="/v1/auth/logout/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
