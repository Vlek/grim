from .basecontainer import BaseContainer
from .baseitem import BaseItem


class BaseCorpse(BaseContainer):

    def __init__(self, items: list[BaseItem]) -> None:
        super().__init__(items)
