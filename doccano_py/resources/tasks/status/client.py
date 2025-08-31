import httpx
import typing

from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class StatusClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def get(
        self, *, task_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """


        GET /v1/tasks/status/{task_id}

        Args:
            task_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.tasks.status.get(task_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/tasks/status/{task_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncStatusClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def get(
        self, *, task_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """


        GET /v1/tasks/status/{task_id}

        Args:
            task_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.tasks.status.get(task_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/tasks/status/{task_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
