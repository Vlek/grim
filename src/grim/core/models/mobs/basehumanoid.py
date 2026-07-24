from . import BaseMob

class BaseHumanoid(BaseMob):

    def __init__(self) -> None:
        super().__init__()

        self.gender: str
