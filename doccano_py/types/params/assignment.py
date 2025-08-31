import pydantic
import typing
import typing_extensions


class Assignment(typing_extensions.TypedDict):
    """
    Assignment
    """

    assignee: typing_extensions.Required[int]

    created_at: typing_extensions.NotRequired[str]

    example: typing_extensions.Required[int]

    id: typing_extensions.NotRequired[str]

    updated_at: typing_extensions.NotRequired[str]


class _SerializerAssignment(pydantic.BaseModel):
    """
    Serializer for Assignment handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    assignee: int = pydantic.Field(
        alias="assignee",
    )
    created_at: typing.Optional[str] = pydantic.Field(alias="created_at", default=None)
    example: int = pydantic.Field(
        alias="example",
    )
    id: typing.Optional[str] = pydantic.Field(alias="id", default=None)
    updated_at: typing.Optional[str] = pydantic.Field(alias="updated_at", default=None)
