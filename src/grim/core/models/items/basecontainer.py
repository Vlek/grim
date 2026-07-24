from . import BaseItem


class BaseContainer(BaseItem):

    def __init__(self, items: list[BaseItem]) -> None:
        super().__init__()
        self.contents: list[BaseItem] = items
