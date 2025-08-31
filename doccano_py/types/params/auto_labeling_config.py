import pydantic
import typing
import typing_extensions


class AutoLabelingConfig(typing_extensions.TypedDict):
    """
    AutoLabelingConfig
    """

    default: typing_extensions.NotRequired[bool]

    id: typing_extensions.NotRequired[int]

    label_mapping: typing_extensions.NotRequired[typing.Dict[str, typing.Any]]

    model_attrs: typing_extensions.NotRequired[typing.Dict[str, typing.Any]]

    model_name: typing_extensions.Required[str]

    task_type: typing_extensions.Required[
        typing_extensions.Literal["Category", "Relation", "Span", "Text"]
    ]

    template: typing_extensions.NotRequired[str]


class _SerializerAutoLabelingConfig(pydantic.BaseModel):
    """
    Serializer for AutoLabelingConfig handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    default: typing.Optional[bool] = pydantic.Field(alias="default", default=None)
    id: typing.Optional[int] = pydantic.Field(alias="id", default=None)
    label_mapping: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(
        alias="label_mapping", default=None
    )
    model_attrs: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(
        alias="model_attrs", default=None
    )
    model_name: str = pydantic.Field(
        alias="model_name",
    )
    task_type: typing_extensions.Literal["Category", "Relation", "Span", "Text"] = (
        pydantic.Field(
            alias="task_type",
        )
    )
    template: typing.Optional[str] = pydantic.Field(alias="template", default=None)
