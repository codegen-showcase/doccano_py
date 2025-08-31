import pydantic
import typing
import typing_extensions


class Tag(typing_extensions.TypedDict):
    """
    Tag
    """

    id: typing_extensions.NotRequired[int]

    project: typing_extensions.NotRequired[int]

    text: typing_extensions.Required[str]


class _SerializerTag(pydantic.BaseModel):
    """
    Serializer for Tag handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    id: typing.Optional[int] = pydantic.Field(alias="id", default=None)
    project: typing.Optional[int] = pydantic.Field(alias="project", default=None)
    text: str = pydantic.Field(
        alias="text",
    )
