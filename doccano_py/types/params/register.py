import pydantic
import typing
import typing_extensions


class Register(typing_extensions.TypedDict):
    """
    Register
    """

    email: typing_extensions.NotRequired[str]

    password1: typing_extensions.Required[str]

    password2: typing_extensions.Required[str]

    username: typing_extensions.Required[str]


class _SerializerRegister(pydantic.BaseModel):
    """
    Serializer for Register handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    email: typing.Optional[str] = pydantic.Field(alias="email", default=None)
    password1: str = pydantic.Field(
        alias="password1",
    )
    password2: str = pydantic.Field(
        alias="password2",
    )
    username: str = pydantic.Field(
        alias="username",
    )
