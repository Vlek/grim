from dataconf import load

from grim import GrimConfig
from grim.client import GrimApp
from grim.core import GrimCore


def main():
    config: GrimConfig = load("./config.yaml", GrimConfig)

    core = GrimCore()
    app = GrimApp(config, core)

    app.run()
