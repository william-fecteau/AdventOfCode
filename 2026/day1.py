import numpy as np
from utils.aoc_utils import AOCDay

class Day1(AOCDay):
    def common(self):
        ids = np.array([int(x) for x in self.inputData])
        self.ids, self.count = np.unique(ids, return_counts=True)

    def part1(self):
        return np.prod(self.ids[self.count.argsort()][-3:])

    def part2(self):
        return np.prod(self.ids[self.count.argsort()][:3])
