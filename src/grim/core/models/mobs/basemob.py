# from . import Notoriety
# TODO: This should probably be a container instead?
from ..items.baseitem import BaseItem


class BaseMob:
    base_hitpoints: int = 30
    base_stamina: int = 20

    def __init__(self) -> None:
        # TODO: Have a calculation that adds additional
        #   hitpoints based on strength?
        self.strength = 1
        # TODO: Same as strength, but this adds stamina?
        self.dexterity = 1

        self.hitpoints_max = self.calcHitpointsMax()
        self.hitpoints = self.hitpoints_max

        self.stamina_max = 1
        self.stamina = self.stamina_max

        self.inventory: list[BaseItem] = []

        # TODO: I kinda want to go with allegiances instead?
        #   It makes it more interesting when things are
        #   on each others side.
        # self.notoriety: Notoriety

    def calcHitpointsMax(self) -> int:
        return BaseMob.base_hitpoints + self.strength * 2

    def calcStaminaMax(self) -> int:
        return BaseMob.base_stamina + self.dexterity * 1
