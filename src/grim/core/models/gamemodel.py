from .player import Player


class GameModel:
    def __init__(self):

        self.player: Player
        """The player's character object."""

        # TODO: Think whether this is a good idea.
        #    We might want to only use this once we save
        #    a game instead of while playing.
        #    dict[str(roomid), Item]?
        # self.items: list[Item]
        """All of the items in the game cross-listed in the map."""

        # TODO: Add in the mobs, too?
        #  Dict[str(roomid), Mob]?

        # TODO: Or should it be:
        #  dict[str(roomid), {Items, Mobs}]?
