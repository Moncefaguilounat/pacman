from pacman.display.mock_engine import MockEngine
from pacman.display.window import PacmanWindow


def main() -> None:
    PacmanWindow(MockEngine()).run()


if __name__ == "__main__":
    main()
