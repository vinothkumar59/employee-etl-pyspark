from configparser import ConfigParser
from pathlib import Path


CONFIG_FILE = Path("config/config.ini")


def read_config():

    config = ConfigParser()

    config.read(CONFIG_FILE)

    return config