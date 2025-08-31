import pydantic
import typing
import typing_extensions


class Member(typing_extensions.TypedDict):
    """
    Member
    """

    id: typing_extensions.NotRequired[int]

    role: typing_extensions.Required[int]

    rolename: typing_extensions.NotRequired[str]

    user: typing_extensions.Required[int]

    username: typing_extensions.NotRequired[str]


class _SerializerMember(pydantic.BaseModel):
    """
    Serializer for Member handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    id: typing.Optional[int] = pydantic.Field(alias="id", default=None)
    role: int = pydantic.Field(
        alias="role",
    )
    rolename: typing.Optional[str] = pydantic.Field(alias="rolename", default=None)
    user: int = pydantic.Field(
        alias="user",
    )
    username: typing.Optional[str] = pydantic.Field(alias="username", default=None)
