import pydantic
import typing
import typing_extensions


class UserDetails(typing_extensions.TypedDict):
    """
    UserDetails
    """

    email: typing_extensions.NotRequired[str]

    first_name: typing_extensions.NotRequired[str]

    last_name: typing_extensions.NotRequired[str]

    pk: typing_extensions.NotRequired[int]

    username: typing_extensions.Required[str]
    """
    Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.
    """


class _SerializerUserDetails(pydantic.BaseModel):
    """
    Serializer for UserDetails handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    email: typing.Optional[str] = pydantic.Field(alias="email", default=None)
    first_name: typing.Optional[str] = pydantic.Field(alias="first_name", default=None)
    last_name: typing.Optional[str] = pydantic.Field(alias="last_name", default=None)
    pk: typing.Optional[int] = pydantic.Field(alias="pk", default=None)
    username: str = pydantic.Field(
        alias="username",
    )
