from dataclasses import dataclass

@dataclass
class Tile:
    walkable: bool
    color: tuple

TILE_GRASS = Tile(True, (100, 200, 100))
TILE_WATER = Tile(False, (100, 150, 255))
TILE_WALL = Tile(False, (80, 80, 80))
TILE_PATH = Tile(True, (180, 160, 140))

class Map:
    def __init__(self, width: int = 20, height: int = 15):
        self.width = width
        self.height = height
        self.tiles = [[TILE_GRASS for _ in range(width)] for _ in range(height)]
        self.setup_default_map()

    def setup_default_map(self):
        for y in range(self.height):
            for x in range(self.width):
                if x == 0 or x == self.width - 1 or y == 0 or y == self.height - 1:
                    self.tiles[y][x] = TILE_WALL
                elif x % 5 == 0 or y % 5 == 0:
                    self.tiles[y][x] = TILE_PATH

    def is_walkable(self, x: int, y: int) -> bool:
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.tiles[y][x].walkable
        return False

    def get_random_grass(self):
        while True:
            x = 1 + self.width - 2
            y = 1 + self.height - 2
            if self.tiles[y][x] == TILE_GRASS:
                return x, y
