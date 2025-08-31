import pydantic
import typing
import typing_extensions


class Login(typing_extensions.TypedDict):
    """
    Login
    """

    email: typing_extensions.NotRequired[str]

    password: typing_extensions.Required[str]

    username: typing_extensions.NotRequired[str]


class _SerializerLogin(pydantic.BaseModel):
    """
    Serializer for Login handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    email: typing.Optional[str] = pydantic.Field(alias="email", default=None)
    password: str = pydantic.Field(
        alias="password",
    )
    username: typing.Optional[str] = pydantic.Field(alias="username", default=None)
