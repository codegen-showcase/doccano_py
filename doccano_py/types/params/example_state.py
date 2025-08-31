import pydantic
import typing
import typing_extensions


class ExampleState(typing_extensions.TypedDict):
    """
    ExampleState
    """

    confirmed_at: typing_extensions.NotRequired[str]

    confirmed_by: typing_extensions.NotRequired[int]

    example: typing_extensions.NotRequired[int]

    id: typing_extensions.NotRequired[int]


class _SerializerExampleState(pydantic.BaseModel):
    """
    Serializer for ExampleState handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    confirmed_at: typing.Optional[str] = pydantic.Field(
        alias="confirmed_at", default=None
    )
    confirmed_by: typing.Optional[int] = pydantic.Field(
        alias="confirmed_by", default=None
    )
    example: typing.Optional[int] = pydantic.Field(alias="example", default=None)
    id: typing.Optional[int] = pydantic.Field(alias="id", default=None)
