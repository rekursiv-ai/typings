from collections import defaultdict

class PunktParameters:
    abbrev_types: set[str]
    collocations: set[tuple[str, ...]]
    sent_starters: set[str]
    ortho_context: defaultdict[str, int]
    def __init__(self) -> None: ...

class PunktSentenceTokenizer:
    def __init__(
        self,
        train_text: str | PunktParameters | None = None,
        verbose: bool = False,
    ) -> None: ...
    def tokenize(self, text: str, realign_boundaries: bool = True) -> list[str]: ...
