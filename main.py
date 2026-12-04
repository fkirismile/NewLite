"""Things Lite — application entry point.

Phase 0: minimal startup stub. Phase 1 will initialize the PySide6
QApplication, main window, database connection, config, and logging here.
"""

from things_lite import __version__


def main() -> None:
    print(f"Things Lite v{__version__}")


if __name__ == "__main__":
    main()
