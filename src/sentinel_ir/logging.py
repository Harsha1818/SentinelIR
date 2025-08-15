from rich.console import Console
from rich.logging import RichHandler
import logging, json, os

def get_logger(name: str, level: str = "INFO", json_mode: bool = False):
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))
    logger.handlers.clear()
    if json_mode:
        class JsonHandler(logging.Handler):
            def emit(self, record):
                payload = {
                    "level": record.levelname,
                    "logger": record.name,
                    "msg": record.getMessage(),
                }
                print(json.dumps(payload))
        logger.addHandler(JsonHandler())
    else:
        console = Console()
        handler = RichHandler(console=console, show_time=True, show_level=True, show_path=False)
        logger.addHandler(handler)
    return logger
