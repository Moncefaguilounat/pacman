from dataclasses import dataclass, field
from enum import Enum
from typing import Mapping, Protocol, Sequence

from pacman.shared.enums import Direction


class GameState(str, Enum):
    MAIN_MENU = "main_menu"
    INSTRUCTIONS = "instructions"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    VICTORY = "victory"
    HIGH_SCORES = "high_scores"


class DisplayCommand(str, Enum):
    START = "start"
    RESUME = "resume"
    PAUSE = "pause"
    MAIN_MENU = "main_menu"
    VIEW_HIGH_SCORES = "view_high_scores"
    VIEW_INSTRUCTIONS = "view_instructions"
    EXIT = "exit"
    CHEAT = "cheat"
    SUBMIT_SCORE = "submit_score"


@dataclass(frozen=True)
class Position:
    x: int
    y: int


@dataclass(frozen=True)
class GhostSnapshot:
    position: Position
    color: str = "red"
    frightened: bool = False
    eaten: bool = False


@dataclass(frozen=True)
class GameSnapshot:
    maze: Sequence[Sequence[int]] = field(default_factory=tuple)
    player: Position | None = None
    player_direction: Direction = Direction.EAST
    ghosts: tuple[GhostSnapshot, ...] = ()
    pac_gums: tuple[Position, ...] = ()
    super_pac_gums: tuple[Position, ...] = ()
    score: int = 0
    lives: int = 0
    level: int = 1
    remaining_time: int = 0
    state: GameState = GameState.MAIN_MENU
    high_scores: tuple[tuple[str, int], ...] = ()


class GameEngine(Protocol):
    def handle_input(self, direction: Direction) -> None:
        ...

    def handle_command(self, command: DisplayCommand) -> None:
        ...

    def get_snapshot(self) -> GameSnapshot | Mapping[str, object]:
        ...
