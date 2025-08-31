import httpx
import typing

from make_api_request import (
    AsyncBaseClient,
    RequestOptions,
    SyncBaseClient,
    default_request_options,
)


class FpClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def revert(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        DELETE /v1/fp/revert/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.fp.revert()
        ```
        """
        self._base_client.request(
            method="DELETE",
            path="/v1/fp/revert/",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    def fetch_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """


        GET /v1/fp/fetch/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.fp.fetch_list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/v1/fp/fetch/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def load_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        Expect the upload ID to be provided with the 'id' parameter
        This may be either an upload_id that is stored in the StoredUpload
        table or it may be the path to a file (relative to the fixed upload
        directory specified by the DJANGO_DRF_FILEPOND_FILE_STORE_PATH
        setting parameter).

        GET /v1/fp/load/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.fp.load_list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/v1/fp/load/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def restore_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """


        GET /v1/fp/restore/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.fp.restore_list()
        ```
        """
        return self._base_client.request(
            method="GET",
            path="/v1/fp/restore/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self, *, chunk_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        This view handles a PATCH request containing a file chunk as part of the
        filepond chunked upload support. The chunk will relate to an existing
        chunked upload configuration created when a new chunked upload request
        was made to the ProcessView.

        PATCH /v1/fp/patch/{chunk_id}

        Args:
            chunk_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.fp.patch(chunk_id="string")
        ```
        """
        return self._base_client.request(
            method="PATCH",
            path=f"/v1/fp/patch/{chunk_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def process(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        This view receives an uploaded file from the filepond client. It
        stores the file in a temporary location and generates a unique ID which
        it associates with the temporary upload. The unique ID is returned to
        the client. If and when the parent form is finally submitted, the unique
        ID is provided and the file is then moved from the temporary store into
        permanent storage in line with the requirements of the parent application.

        POST /v1/fp/process/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.fp.process()
        ```
        """
        return self._base_client.request(
            method="POST",
            path="/v1/fp/process/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncFpClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def revert(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        DELETE /v1/fp/revert/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.fp.revert()
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path="/v1/fp/revert/",
            auth_names=["Basic"],
            cast_to=type(None),
            request_options=request_options or default_request_options(),
        )

    async def fetch_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """


        GET /v1/fp/fetch/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.fp.fetch_list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/v1/fp/fetch/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def load_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        Expect the upload ID to be provided with the 'id' parameter
        This may be either an upload_id that is stored in the StoredUpload
        table or it may be the path to a file (relative to the fixed upload
        directory specified by the DJANGO_DRF_FILEPOND_FILE_STORE_PATH
        setting parameter).

        GET /v1/fp/load/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.fp.load_list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/v1/fp/load/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def restore_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """


        GET /v1/fp/restore/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.fp.restore_list()
        ```
        """
        return await self._base_client.request(
            method="GET",
            path="/v1/fp/restore/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self, *, chunk_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        This view handles a PATCH request containing a file chunk as part of the
        filepond chunked upload support. The chunk will relate to an existing
        chunked upload configuration created when a new chunked upload request
        was made to the ProcessView.

        PATCH /v1/fp/patch/{chunk_id}

        Args:
            chunk_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.fp.patch(chunk_id="string")
        ```
        """
        return await self._base_client.request(
            method="PATCH",
            path=f"/v1/fp/patch/{chunk_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def process(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> httpx.Response:
        """
        This view receives an uploaded file from the filepond client. It
        stores the file in a temporary location and generates a unique ID which
        it associates with the temporary upload. The unique ID is returned to
        the client. If and when the parent form is finally submitted, the unique
        ID is provided and the file is then moved from the temporary store into
        permanent storage in line with the requirements of the parent application.

        POST /v1/fp/process/

        Args:
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.fp.process()
        ```
        """
        return await self._base_client.request(
            method="POST",
            path="/v1/fp/process/",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
