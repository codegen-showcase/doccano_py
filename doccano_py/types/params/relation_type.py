import pydantic
import typing
import typing_extensions


class RelationType(typing_extensions.TypedDict):
    """
    RelationType
    """

    background_color: typing_extensions.NotRequired[str]

    id: typing_extensions.NotRequired[int]

    prefix_key: typing_extensions.NotRequired[
        typing.Optional[typing_extensions.Literal["ctrl", "ctrl shift", "shift"]]
    ]

    suffix_key: typing_extensions.NotRequired[
        typing.Optional[
            typing_extensions.Literal[
                "0",
                "1",
                "2",
                "3",
                "4",
                "5",
                "6",
                "7",
                "8",
                "9",
                "a",
                "b",
                "c",
                "d",
                "e",
                "f",
                "g",
                "h",
                "i",
                "j",
                "k",
                "l",
                "m",
                "n",
                "o",
                "p",
                "q",
                "r",
                "s",
                "t",
                "u",
                "v",
                "w",
                "x",
                "y",
                "z",
            ]
        ]
    ]

    text: typing_extensions.Required[str]

    text_color: typing_extensions.NotRequired[str]


class _SerializerRelationType(pydantic.BaseModel):
    """
    Serializer for RelationType handling case conversions
    and file omissions as dictated by the API
    """

    model_config = pydantic.ConfigDict(
        populate_by_name=True,
    )

    background_color: typing.Optional[str] = pydantic.Field(
        alias="background_color", default=None
    )
    id: typing.Optional[int] = pydantic.Field(alias="id", default=None)
    prefix_key: typing.Optional[
        typing_extensions.Literal["ctrl", "ctrl shift", "shift"]
    ] = pydantic.Field(alias="prefix_key", default=None)
    suffix_key: typing.Optional[
        typing_extensions.Literal[
            "0",
            "1",
            "2",
            "3",
            "4",
            "5",
            "6",
            "7",
            "8",
            "9",
            "a",
            "b",
            "c",
            "d",
            "e",
            "f",
            "g",
            "h",
            "i",
            "j",
            "k",
            "l",
            "m",
            "n",
            "o",
            "p",
            "q",
            "r",
            "s",
            "t",
            "u",
            "v",
            "w",
            "x",
            "y",
            "z",
        ]
    ] = pydantic.Field(alias="suffix_key", default=None)
    text: str = pydantic.Field(
        alias="text",
    )
    text_color: typing.Optional[str] = pydantic.Field(alias="text_color", default=None)
