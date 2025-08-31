import pydantic
import typing
import typing_extensions


class Comment(typing_extensions.TypedDict):
    """
    Comment
    """

    created_at: typing_extensions.NotRequired[str]

    example: typing_extensions.NotRequired[int]

    id: typing_extensions.NotRequired[int]

    text: typing_extensions.Required[str]

    user: typing_extensions.NotRequired[typing.Optional[int]]

    username: typing_extensions.NotRequired[str]


class _SerializerComment(pydantic.BaseModel):
    """
    Serializer for Comment handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    created_at: typing.Optional[str] = pydantic.Field(alias="created_at", default=None)
    example: typing.Optional[int] = pydantic.Field(alias="example", default=None)
    id: typing.Optional[int] = pydantic.Field(alias="id", default=None)
    text: str = pydantic.Field(
        alias="text",
    )
    user: typing.Optional[int] = pydantic.Field(alias="user", default=None)
    username: typing.Optional[str] = pydantic.Field(alias="username", default=None)
