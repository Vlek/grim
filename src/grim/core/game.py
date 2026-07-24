"""
Grim's Game Engine
"""

from .models import Player, Room


class GameEngine:
    def __init__(self) -> None:
        self.player: Player = Player()
        "The current user's character that is playing the game."
        self.current_room: Room
        "The room the player resides in currently."
        self.rooms: list[Room] = []
        "A list of all of the rooms in the game."
