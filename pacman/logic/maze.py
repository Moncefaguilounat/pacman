from pacman.shared.enums import Direction
from collections import deque


class Maze:

    DIRECTION_OFFSETS = {
        Direction.NORTH: (0, -1),
        Direction.EAST: (1, 0),
        Direction.SOUTH: (0, 1),
        Direction.WEST: (-1, 0),
    }

    OPPOSITE_DIRECTION = {
        Direction.NORTH: Direction.SOUTH,
        Direction.EAST: Direction.WEST,
        Direction.SOUTH: Direction.NORTH,
        Direction.WEST: Direction.EAST,
    }

    def __init__(self, grid: list[list[int]]) -> None:
        self._grid = grid
        self._height = len(grid)
        self._width = len(grid[0]) if grid else 0

    def is_inside(self, x: int, y: int) -> bool:
        return 0 <= x < self._width and 0 <= y < self._height

    def is_walkable(self, x: int, y: int) -> bool:
        if not self.is_inside(x, y):
            return False

        return self._grid[y][x] != 15

    def can_move(self, x: int, y: int, direction: Direction) -> bool:
        if not self.is_walkable(x, y):
            return False

        dx, dy = self.DIRECTION_OFFSETS[direction]

        nx = x + dx
        ny = y + dy

        if not self.is_walkable(nx, ny):
            return False

        current_cell = self._grid[y][x]
        next_cell = self._grid[ny][nx]

        opposite = self.OPPOSITE_DIRECTION[direction]

        current_wall = current_cell & direction.value
        next_wall = next_cell & opposite.value

        return current_wall == 0 and next_wall == 0

    def get_neighbors(self, x: int, y: int) -> list[tuple[int, int]]:
        neighbors = []
        for direction in Direction:
            dx, dy = self.DIRECTION_OFFSETS[direction]
            nx = x + dx
            ny = y + dy
            if self.can_move(x, y, direction):
                neighbors.append((nx, ny))
        return neighbors

    def get_adjacent_positions(self, x: int, y: int) -> list[tuple[int, int]]:
        positions = []

        for dx, dy, in self.DIRECTION_OFFSETS.values():
            nx = x + dx
            ny = y + dy
            if self.is_inside(nx, ny):
                positions.append((nx, ny))
        return positions

    def find_player_spawn_position(self) -> tuple[int, int] | None:

        center_x = self._width // 2
        center_y = self._height // 2

        if self.is_walkable(center_x, center_y):
            return (center_x, center_y)

        queue = deque([(center_x, center_y)])

        visited = {(center_x, center_y)}

        while queue:
            x, y = queue.popleft()
            if self.is_walkable(x, y):
                return (x, y)

            for position in self.get_adjacent_positions(x, y):
                if position not in visited:
                    visited.add(position)
                    queue.append(position)
        return None
