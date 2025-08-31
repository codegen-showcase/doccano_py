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


class ConfigsClient:
    def __init__(self, *, base_client: SyncBaseClient):
        self._base_client = base_client

    def delete(
        self,
        *,
        config_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/auto-labeling/configs/{config_id}

        Args:
            config_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.auto_labeling.configs.delete(
            config_id="string", project_id="string"
        )
        ```
        """
        self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/auto-labeling/configs/{config_id}",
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


        GET /v1/projects/{project_id}/auto-labeling/configs

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.auto_labeling.configs.list(project_id="string")
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/auto-labeling/configs",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def get(
        self,
        *,
        config_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/auto-labeling/configs/{config_id}

        Args:
            config_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.auto_labeling.configs.get(
            config_id="string", project_id="string"
        )
        ```
        """
        return self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/auto-labeling/configs/{config_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def patch(
        self,
        *,
        config_id: str,
        model_name: str,
        project_id: str,
        task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"],
        default: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        label_mapping: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model_attrs: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        template: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/auto-labeling/configs/{config_id}

        Args:
            default: bool
            id: int
            label_mapping: typing.Dict[str, typing.Any]
            model_attrs: typing.Dict[str, typing.Any]
            template: str
            config_id: str
            model_name: str
            project_id: str
            task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"]
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.auto_labeling.configs.patch(
            config_id="string",
            model_name="string",
            project_id="string",
            task_type="Category",
        )
        ```
        """
        _json = to_encodable(
            item={
                "default": default,
                "id": id,
                "label_mapping": label_mapping,
                "model_attrs": model_attrs,
                "template": template,
                "model_name": model_name,
                "task_type": task_type,
            },
            dump_with=params._SerializerAutoLabelingConfig,
        )
        return self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/auto-labeling/configs/{config_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def create(
        self,
        *,
        model_name: str,
        project_id: str,
        task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"],
        default: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        label_mapping: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model_attrs: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        template: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/auto-labeling/configs

        Args:
            default: bool
            id: int
            label_mapping: typing.Dict[str, typing.Any]
            model_attrs: typing.Dict[str, typing.Any]
            template: str
            model_name: str
            project_id: str
            task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"]
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.auto_labeling.configs.create(
            model_name="string", project_id="string", task_type="Category"
        )
        ```
        """
        _json = to_encodable(
            item={
                "default": default,
                "id": id,
                "label_mapping": label_mapping,
                "model_attrs": model_attrs,
                "template": template,
                "model_name": model_name,
                "task_type": task_type,
            },
            dump_with=params._SerializerAutoLabelingConfig,
        )
        return self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/auto-labeling/configs",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    def update(
        self,
        *,
        config_id: str,
        model_name: str,
        project_id: str,
        task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"],
        default: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        label_mapping: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model_attrs: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        template: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/auto-labeling/configs/{config_id}

        Args:
            default: bool
            id: int
            label_mapping: typing.Dict[str, typing.Any]
            model_attrs: typing.Dict[str, typing.Any]
            template: str
            config_id: str
            model_name: str
            project_id: str
            task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"]
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        client.projects.auto_labeling.configs.update(
            config_id="string",
            model_name="string",
            project_id="string",
            task_type="Category",
        )
        ```
        """
        _json = to_encodable(
            item={
                "default": default,
                "id": id,
                "label_mapping": label_mapping,
                "model_attrs": model_attrs,
                "template": template,
                "model_name": model_name,
                "task_type": task_type,
            },
            dump_with=params._SerializerAutoLabelingConfig,
        )
        return self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/auto-labeling/configs/{config_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )


class AsyncConfigsClient:
    def __init__(self, *, base_client: AsyncBaseClient):
        self._base_client = base_client

    async def delete(
        self,
        *,
        config_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        DELETE /v1/projects/{project_id}/auto-labeling/configs/{config_id}

        Args:
            config_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.auto_labeling.configs.delete(
            config_id="string", project_id="string"
        )
        ```
        """
        await self._base_client.request(
            method="DELETE",
            path=f"/v1/projects/{project_id}/auto-labeling/configs/{config_id}",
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


        GET /v1/projects/{project_id}/auto-labeling/configs

        Args:
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.auto_labeling.configs.list(project_id="string")
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/auto-labeling/configs",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def get(
        self,
        *,
        config_id: str,
        project_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        GET /v1/projects/{project_id}/auto-labeling/configs/{config_id}

        Args:
            config_id: str
            project_id: str
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.auto_labeling.configs.get(
            config_id="string", project_id="string"
        )
        ```
        """
        return await self._base_client.request(
            method="GET",
            path=f"/v1/projects/{project_id}/auto-labeling/configs/{config_id}",
            auth_names=["Basic"],
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def patch(
        self,
        *,
        config_id: str,
        model_name: str,
        project_id: str,
        task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"],
        default: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        label_mapping: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model_attrs: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        template: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PATCH /v1/projects/{project_id}/auto-labeling/configs/{config_id}

        Args:
            default: bool
            id: int
            label_mapping: typing.Dict[str, typing.Any]
            model_attrs: typing.Dict[str, typing.Any]
            template: str
            config_id: str
            model_name: str
            project_id: str
            task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"]
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.auto_labeling.configs.patch(
            config_id="string",
            model_name="string",
            project_id="string",
            task_type="Category",
        )
        ```
        """
        _json = to_encodable(
            item={
                "default": default,
                "id": id,
                "label_mapping": label_mapping,
                "model_attrs": model_attrs,
                "template": template,
                "model_name": model_name,
                "task_type": task_type,
            },
            dump_with=params._SerializerAutoLabelingConfig,
        )
        return await self._base_client.request(
            method="PATCH",
            path=f"/v1/projects/{project_id}/auto-labeling/configs/{config_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def create(
        self,
        *,
        model_name: str,
        project_id: str,
        task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"],
        default: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        label_mapping: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model_attrs: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        template: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        POST /v1/projects/{project_id}/auto-labeling/configs

        Args:
            default: bool
            id: int
            label_mapping: typing.Dict[str, typing.Any]
            model_attrs: typing.Dict[str, typing.Any]
            template: str
            model_name: str
            project_id: str
            task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"]
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.auto_labeling.configs.create(
            model_name="string", project_id="string", task_type="Category"
        )
        ```
        """
        _json = to_encodable(
            item={
                "default": default,
                "id": id,
                "label_mapping": label_mapping,
                "model_attrs": model_attrs,
                "template": template,
                "model_name": model_name,
                "task_type": task_type,
            },
            dump_with=params._SerializerAutoLabelingConfig,
        )
        return await self._base_client.request(
            method="POST",
            path=f"/v1/projects/{project_id}/auto-labeling/configs",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )

    async def update(
        self,
        *,
        config_id: str,
        model_name: str,
        project_id: str,
        task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"],
        default: typing.Union[
            typing.Optional[bool], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        id: typing.Union[
            typing.Optional[int], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        label_mapping: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        model_attrs: typing.Union[
            typing.Optional[typing.Dict[str, typing.Any]], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        template: typing.Union[
            typing.Optional[str], type_utils.NotGiven
        ] = type_utils.NOT_GIVEN,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> httpx.Response:
        """


        PUT /v1/projects/{project_id}/auto-labeling/configs/{config_id}

        Args:
            default: bool
            id: int
            label_mapping: typing.Dict[str, typing.Any]
            model_attrs: typing.Dict[str, typing.Any]
            template: str
            config_id: str
            model_name: str
            project_id: str
            task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"]
            request_options: Additional options to customize the HTTP request

        Returns:


        Raises:
            ApiError: A custom exception class that provides additional context
                for API errors, including the HTTP status code and response body.

        Examples:
        ```py
        await client.projects.auto_labeling.configs.update(
            config_id="string",
            model_name="string",
            project_id="string",
            task_type="Category",
        )
        ```
        """
        _json = to_encodable(
            item={
                "default": default,
                "id": id,
                "label_mapping": label_mapping,
                "model_attrs": model_attrs,
                "template": template,
                "model_name": model_name,
                "task_type": task_type,
            },
            dump_with=params._SerializerAutoLabelingConfig,
        )
        return await self._base_client.request(
            method="PUT",
            path=f"/v1/projects/{project_id}/auto-labeling/configs/{config_id}",
            auth_names=["Basic"],
            json=_json,
            cast_to=httpx.Response,
            request_options=request_options or default_request_options(),
        )
