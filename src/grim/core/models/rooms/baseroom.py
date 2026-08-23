from .. import Player
from ..items import BaseHerb, BaseItem, BaseTrap
from ..mobs import BaseMob
from .directions import Directions


class Room:
    def __init__(self, description: str) -> None:
        self.description: str | function = description
        "The user-friendly description given when traversing to the given room."
        # self.exits: dict[Directions, BaseRoom] = exits
        # "All of the exits out of a given room"
        # self.mobs: list[BaseMob]
        # "The mobiles that reside in the given room"
        # self.examinable_objects: dict[str, BaseItem] = {}
        # "Items in a given room that the user could use the examine keyword to get more info about."
        # self.items: list[BaseItem] = []
        # "Items left on the ground of the room."
        # self.herbs: list[BaseHerb] = []
        # "The herbs a player can find in the given room."
        # self.herb_search_timeout: TimeSpan | None = None
        # self.traps: list[BaseTrap] = []
        # "The traps that are in the room."
        # self.spawners: list[BaseSpawner] = []
        # "Collection of things that spawn new items/mobs in the given room."

    def enterRoom(self, player: Player) -> None:
        """Handle the events for the player entering the room."""
        # Let the traps do their thing

        # Kick off all mobs having a chance to react.

        # If there are any on-enter triggers, do them here (might need to add an additional function).
        ...

    def exitRoom(self, player: Player) -> None:
        """Handle the events for the player leaving the room."""
        # Unregister the mob reactions, give aggro'd mobs a chance to follow
        ...
