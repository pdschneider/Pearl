# main.py
import sys
import logging
from src.utils.dependencies import check_dependencies
check_dependencies()
from config import globs
from src.utils.startup import startup
from src.qt_interface.qt_interface import create_qt_interface
from src.utils.startup import startup
from src.utils.save_settings import save_all_settings
from src.interface.setup.setup_wizard import create_wizard
from packaging import version


# Tests dependencies and sets flags
startup(globs)


# Trigger wizard if first time using the app
if version.parse(globs.previous_version) == version.parse("0.1.0"):
    create_wizard(globs)


def on_closing():
    """Saves all settings and shuts down logging before closing the program."""
    try:
        save_all_settings(globs, reject_toast=True)
    except Exception as e:
        logging.error(f"Error occurred when saving settings: {e}")
    logging.shutdown()


if __name__ == "__main__":
    # Initialize GUI
    create_qt_interface(globs)
    sys.exit(globs.app.exec())
