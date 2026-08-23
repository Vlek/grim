from pygame import mixer
from textual import events
from textual.app import ComposeResult
from textual.containers import Center, VerticalGroup
from textual.screen import Screen
from textual.widgets import Button, Static

logo: str = r"""
  ________       __         
 /  _____/______|__| _____  
/   \  __\_  __ \  |/     \ 
\    \_\  \  | \/  |  Y Y  \
 \______  /__|  |__|__|_|  /
        \/               \/ 
"""


class StartScreen(Screen):
    CSS = """
    Screen {
        align: center middle;
        width: auto;
        height: 100%;
        layout: vertical;
    }
    
    #title {
        align: center top;
        width: auto;
        height: auto;
    }

    Button {
        align: center middle;
        width: auto;
    }
    """

    def compose(self) -> ComposeResult:
        with Center():
            yield Static(logo, id="title")
        with Center():
            yield Button("Play", id="play")
            yield Button("Quit", id="quit")

    def on_key(self, event: events.Key) -> None:
        match event.key:
            case "j":
                self.focus_next()
            case "k":
                self.focus_previous()
            case "up":
                self.focus_previous()
            case "down":
                self.focus_next()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id

        match button_id:
            case "play":
                self.app.push_screen("saveselection")
            case "quit":
                self.app.exit("Goodbye, thanks for playing.")

    def on_mount(self) -> None:
        ...
        # mixer.init()
        # mixer.music.load("./static/intro.mp3")
        # mixer.music.play()
