import pydantic
import typing_extensions


class PasswordReset(typing_extensions.TypedDict):
    """
    PasswordReset
    """

    email: typing_extensions.Required[str]


class _SerializerPasswordReset(pydantic.BaseModel):
    """
    Serializer for PasswordReset handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    email: str = pydantic.Field(
        alias="email",
    )
