from typing import Self, override

from ...configuration_utils import PretrainedConfig

class MuseGlimmerConfig(PretrainedConfig):
    def __init__(self, **kwargs: object) -> None: ...
    @classmethod
    @override
    def from_dict(cls, config_dict: dict[str, object], **kwargs: object) -> Self: ...
