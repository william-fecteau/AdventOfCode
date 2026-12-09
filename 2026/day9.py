import numpy as np
from scipy.signal import convolve2d
from utils.aoc_utils import AOCDay

class Day9(AOCDay):
    def common(self):
        grid = []
        for line in self.inputData:
            grid.append([c for c in line])
        self.grid = np.array(grid)

        self.tiles = {
            # Symbol: ([connections], price),
            "#": (set([]), 0),
            ".": (set(["up", "down", "left", "right"]), 0),
            "|": (set(["up", "down"]), 2),
            "-": (set(["left", "right"]), 3),
            "F": (set(["right", "down"]), 5),
            "7": (set(["down", "left"]), 7),
            "L": (set(["right", "up"]), 11),
            "J": (set(["up", "left"]), 13)
        }

    def is_in_bounds(self, i, j):
        n, m = self.grid.shape
        return 0 <= i <= n-1 and 0 <= j <= m-1

    def get_connections(self, i, j, include_dot):
        if not self.is_in_bounds(i, j):
            return []

        if not include_dot and self.grid[i,j] == ".":
            return []

        return self.tiles[self.grid[i, j]][0] # type: ignore

    def get_price(self, i, j):
        position_factor = 1 + i + 1000*j
        return self.tiles[self.grid[i, j]][1] * position_factor # type: ignore

    def deduce(self, possible_conn):
        for tile, (connections, price) in self.tiles.items():
            if possible_conn == connections:
                return tile
        raise Exception("Impossible to deduce")

    def check_possible_conn(self, i, j, include_dot):
        possible_conn = set()

        up_conn = self.get_connections(i-1, j, include_dot)
        if "down" in up_conn:
            possible_conn.add("up")
        
        down_conn = self.get_connections(i+1, j, include_dot)
        if "up" in down_conn:
            possible_conn.add("down")

        left_conn = self.get_connections(i, j-1, include_dot)
        if "right" in left_conn:
            possible_conn.add("left")

        right_conn = self.get_connections(i, j+1, include_dot)
        if "left" in right_conn:
            possible_conn.add("right")
        
        return possible_conn

    def part1(self):
        changed = True

        while changed:
            changed = False
            dot_idxs = np.argwhere(self.grid == ".")
            for i,j in dot_idxs:
                # Deduct with corners
                possible_conn = self.check_possible_conn(i,j,include_dot=False)
                if len(possible_conn) == 2:
                    self.grid[i,j] = self.deduce(possible_conn)
                    changed = True
                
                # Deduct with dots
                possible_conn = self.check_possible_conn(i,j,include_dot=True)
                if len(possible_conn) == 2:
                    self.grid[i,j] = self.deduce(possible_conn)
                    changed = True
        
        # Compute cost
        n, m = self.grid.shape
        cost = 0
        for i in range(n):
            for j in range(m):
                cost += self.get_price(i, j)
        
        return cost
                
    def part2(self):
        return 0
