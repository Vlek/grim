from enum import Enum


class Directions(Enum):
    north = {"north", "n"}
    east = {"east", "e"}
    south = {"south", "s"}
    west = {"west", "w"}
    up = {"up", "u"}
    down = {"down", "d"}
    northeast = {"northeast", "ne"}
    southeast = {"southeast", "se"}
    southwest = {"southwest", "sw"}
    northwest = {"northwest", "nw"}
