import pydantic
import typing_extensions


class PasswordResetConfirm(typing_extensions.TypedDict):
    """
    PasswordResetConfirm
    """

    new_password1: typing_extensions.Required[str]

    new_password2: typing_extensions.Required[str]

    token: typing_extensions.Required[str]

    uid: typing_extensions.Required[str]


class _SerializerPasswordResetConfirm(pydantic.BaseModel):
    """
    Serializer for PasswordResetConfirm handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    new_password1: str = pydantic.Field(
        alias="new_password1",
    )
    new_password2: str = pydantic.Field(
        alias="new_password2",
    )
    token: str = pydantic.Field(
        alias="token",
    )
    uid: str = pydantic.Field(
        alias="uid",
    )
