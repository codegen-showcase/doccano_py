import pydantic
import typing
import typing_extensions


class SocialLogin(typing_extensions.TypedDict):
    """
    SocialLogin
    """

    access_token: typing_extensions.NotRequired[str]

    code: typing_extensions.NotRequired[str]

    id_token: typing_extensions.NotRequired[str]


class _SerializerSocialLogin(pydantic.BaseModel):
    """
    Serializer for SocialLogin handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    access_token: typing.Optional[str] = pydantic.Field(
        alias="access_token", default=None
    )
    code: typing.Optional[str] = pydantic.Field(alias="code", default=None)
    id_token: typing.Optional[str] = pydantic.Field(alias="id_token", default=None)
