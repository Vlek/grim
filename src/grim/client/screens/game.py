from asyncio import create_task, sleep
from datetime import datetime
from random import choice, randint

from textual import events, on
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.notifications import Notify
from textual.screen import Screen
from textual.widgets import (Button, DataTable, Input, RichLog, Static,
                             TabbedContent, TabPane)

from grim.core import GrimCore


class GameScreen(Screen):

    CSS = """
    #tabBar {
        dock: top;
    }
    
    #gamelog {
        margin: 0 1 1 1;
    }
    
    #gameinput {
        dock: bottom;
        margin: 0 0 1 0;
    }

    ToastRack {
        align: right top;
    }
    """

    def __init__(self, saveGameData) -> None: ...

    def compose(self) -> ComposeResult:
        self.gamecore = GrimCore()

        self.gameLog = RichLog(wrap=True, id="gamelog")
        self.gameInput = Input(id="gameinput")

        self.inventory = DataTable(id="inventory")
        # Columns should be different depending on
        # Columns: Name, type, weight, value?
        #     might also want value/weight
        # Also, the columns should be different based on
        #    what filtered menu we're looking at. Armor and
        #    weapons should have columns for dps/armor rating.
        self.inventory.add_columns("Name", "Type", "Weight", "Value")

        with TabbedContent(id="tabBar", initial="log"):
            with TabPane("Log", id="log"):
                # TODO: Look into removing game log from tab order?
                yield self.gameLog
                yield self.gameInput
            with TabPane("Inventory", id="inventory"):
                # TODO: Add icons for items
                yield self.inventory
            with TabPane("Character", id="character"):
                pass
            with TabPane("Quests", id="quests"):
                # TODO: We should have toasts on new quest added, completed, new info
                pass
            with TabPane("Notes", id="notes"):
                pass
            with TabPane("Scripts", id="scripts"):
                pass
            with TabPane("Options", id="options"):
                pass

        create_task(self.async_test(self))

    def on_mount(self) -> None:
        self.gameInput.focus()

    def on_msg(self, text: str) -> None:
        timestamp: str = datetime.now().strftime("%I:%M:%S")

        self.gameLog.write(f"[{timestamp}]: {text}")

    @on(Input.Submitted)
    def submit_input(self, event: Input.Submitted) -> None:
        self.gameInput.clear()

        self.on_msg(event.value)

    @staticmethod
    async def async_test(ui) -> None:
        """
        Test to ensure we can run something in the background and get text out.

        We pass an eventhandler function that can be called on output from this
        function and it can be handled by the UI without having to have its
        grubby mits in the GrimCore internals.

        We're probably going to have to message broker this. I am trying to play
        games with the self object here without passing it and it's not working.
        """
        while True:
            await sleep(randint(10, 30))

            msgs = [
                "A breeze picks up causing the trees to gently sway around you.",
                "A bird flies to a nearby tree and rests on a branch nearby.",
                "Ants below your feet scurry aimlessly as you step in their line.",
            ]

            ui.on_msg(choice(msgs))
