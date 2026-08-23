"""
Grim's Game Engine
"""

from .models import Player, Room


class GrimCore:
    def __init__(self) -> None:
        self.player: Player = Player()
        "The current user's character that is playing the game."
        self.current_room: Room
        "The room the player resides in currently."
        # TODO: Turn this into a Map or something with
        #   a Dict[str, Room] where str is the id?
        self.rooms: list[Room] = []
        "A list of all of the rooms in the game."
