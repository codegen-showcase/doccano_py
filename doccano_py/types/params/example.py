import pydantic
import typing
import typing_extensions


class Example(typing_extensions.TypedDict):
    """
    Example
    """

    annotation_approver: typing_extensions.NotRequired[str]

    assignments: typing_extensions.NotRequired[str]

    comment_count: typing_extensions.NotRequired[str]

    filename: typing_extensions.NotRequired[str]

    id: typing_extensions.NotRequired[int]

    is_confirmed: typing_extensions.NotRequired[str]

    meta: typing_extensions.NotRequired[typing.Dict[str, typing.Any]]

    score: typing_extensions.NotRequired[float]

    text: typing_extensions.NotRequired[typing.Optional[str]]

    upload_name: typing_extensions.NotRequired[str]


class _SerializerExample(pydantic.BaseModel):
    """
    Serializer for Example handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    annotation_approver: typing.Optional[str] = pydantic.Field(
        alias="annotation_approver", default=None
    )
    assignments: typing.Optional[str] = pydantic.Field(
        alias="assignments", default=None
    )
    comment_count: typing.Optional[str] = pydantic.Field(
        alias="comment_count", default=None
    )
    filename: typing.Optional[str] = pydantic.Field(alias="filename", default=None)
    id: typing.Optional[int] = pydantic.Field(alias="id", default=None)
    is_confirmed: typing.Optional[str] = pydantic.Field(
        alias="is_confirmed", default=None
    )
    meta: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(
        alias="meta", default=None
    )
    score: typing.Optional[float] = pydantic.Field(alias="score", default=None)
    text: typing.Optional[str] = pydantic.Field(alias="text", default=None)
    upload_name: typing.Optional[str] = pydantic.Field(
        alias="upload_name", default=None
    )
