import httpx
import typing

from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class MeClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """


        GET /v1/me

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.me.list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/v1/me",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncMeClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """


        GET /v1/me

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.me.list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/v1/me",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
