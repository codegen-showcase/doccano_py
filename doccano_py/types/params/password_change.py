import pydantic
import typing_extensions


class PasswordChange(typing_extensions.TypedDict):
    """
    PasswordChange
    """

    new_password1: typing_extensions.Required[str]

    new_password2: typing_extensions.Required[str]


class _SerializerPasswordChange(pydantic.BaseModel):
    """
    Serializer for PasswordChange handling case conversions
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
