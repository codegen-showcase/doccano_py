import httpx
import typing

from doccano_py.types import params
from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
    to_encodable,
)


class PasswordClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def change(
        self,
        *,
        new_password1: str,
        new_password2: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """
        Calls Django Auth SetPasswordForm save method.

        Accepts the following POST parameters: new_password1, new_password2
        Returns the success/fail message.

        POST /v1/auth/password/change/

        Args:
            new_password1: str
            new_password2: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.auth.password.change(new_password1="string", new_password2="string")
        ```
        """
        _json = to_encodable(
            item={"new_password1": new_password1, "new_password2": new_password2},
            dump_with=params._SerializerPasswordChange,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/auth/password/change/",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def reset(
        self, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        Calls Django Auth PasswordResetForm save method.

        Accepts the following POST parameters: email
        Returns the success/fail message.

        POST /v1/auth/password/reset/

        Args:
            email: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.auth.password.reset(email="mail@example.com")
        ```
        """
        _json = to_encodable(
            item={"email": email}, dump_with=params._SerializerPasswordReset
        )
        return self._base_client.request(
            method="POST",
            path="/v1/auth/password/reset/",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def reset_confirm(
        self,
        *,
        new_password1: str,
        new_password2: str,
        token: str,
        uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """
        Password reset e-mail link is confirmed, therefore
        this resets the user's password.

        Accepts the following POST parameters: token, uid,
            new_password1, new_password2
        Returns the success/fail message.

        POST /v1/auth/password/reset/confirm/

        Args:
            new_password1: str
            new_password2: str
            token: str
            uid: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.auth.password.reset_confirm(
            new_password1="string", new_password2="string", token="string", uid="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "new_password1": new_password1,
                "new_password2": new_password2,
                "token": token,
                "uid": uid,
            },
            dump_with=params._SerializerPasswordResetConfirm,
        )
        return self._base_client.request(
            method="POST",
            path="/v1/auth/password/reset/confirm/",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncPasswordClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def change(
        self,
        *,
        new_password1: str,
        new_password2: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """
        Calls Django Auth SetPasswordForm save method.

        Accepts the following POST parameters: new_password1, new_password2
        Returns the success/fail message.

        POST /v1/auth/password/change/

        Args:
            new_password1: str
            new_password2: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.auth.password.change(
            new_password1="string", new_password2="string"
        )
        ```
        """
        _json = to_encodable(
            item={"new_password1": new_password1, "new_password2": new_password2},
            dump_with=params._SerializerPasswordChange,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/auth/password/change/",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def reset(
        self, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        Calls Django Auth PasswordResetForm save method.

        Accepts the following POST parameters: email
        Returns the success/fail message.

        POST /v1/auth/password/reset/

        Args:
            email: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.auth.password.reset(email="mail@example.com")
        ```
        """
        _json = to_encodable(
            item={"email": email}, dump_with=params._SerializerPasswordReset
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/auth/password/reset/",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def reset_confirm(
        self,
        *,
        new_password1: str,
        new_password2: str,
        token: str,
        uid: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """
        Password reset e-mail link is confirmed, therefore
        this resets the user's password.

        Accepts the following POST parameters: token, uid,
            new_password1, new_password2
        Returns the success/fail message.

        POST /v1/auth/password/reset/confirm/

        Args:
            new_password1: str
            new_password2: str
            token: str
            uid: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.auth.password.reset_confirm(
            new_password1="string", new_password2="string", token="string", uid="string"
        )
        ```
        """
        _json = to_encodable(
            item={
                "new_password1": new_password1,
                "new_password2": new_password2,
                "token": token,
                "uid": uid,
            },
            dump_with=params._SerializerPasswordResetConfirm,
        )
        return await self._base_client.request(
            method="POST",
            path="/v1/auth/password/reset/confirm/",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
