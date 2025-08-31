import httpx
import typing

from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class LabelExtractorTestingClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def create(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/auto-labeling/label-extractor-testing

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.auto_labeling.label_extractor_testing.create(
            project_id="string"
        )
        ```
        """
        return self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/auto-labeling/label-extractor-testing",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncLabelExtractorTestingClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def create(
        self,
        *,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/auto-labeling/label-extractor-testing

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.auto_labeling.label_extractor_testing.create(
            project_id="string"
        )
        ```
        """
        return await self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/auto-labeling/label-extractor-testing",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
