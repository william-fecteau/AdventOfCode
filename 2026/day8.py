import copy
import math

from utils.aoc_utils import AOCDay
import numpy as np

class Day8(AOCDay):
    def common(self):
        self.seed = self.inputData[0].split(" ")[1]
        self.start = int(self.inputData[1].split(" ")[2])
        self.length = int(self.inputData[2].split(" ")[2])

    def find_pass(self, seed, start, length):
        target_length = start + length

        extended_seed = copy.copy(seed)
        N = 1
        while len(extended_seed) < target_length:
            to_repeat = extended_seed[N-1:2*N-1]
            extended_seed += to_repeat[::-1]
            N+=1

        return extended_seed[self.start-1:self.start+self.length-1]

    def at_position(self, i, length):
        l_target = i
        l_0 = len(self.seed)

        if i <= l_0:
            return self.seed[i-1]

        coeffs = [1, 1, -2*(l_target-l_0)]
        roots = np.roots(coeffs)
        n = math.ceil([r for r in roots if r > 0][0])

        # Is it n or n-1?
        n_end = l_0 + n*(n+1) // 2
        n_start = n_end - n + 1
        if not n_start <= i <= n_end:
            n-=1

        n_end = l_0 + n*(n+1) // 2
        n_start = n_end - n + 1

        pos = (i - n_start) % n
        next_pos = 2*n - pos - 1

        return self.at_position(next_pos, n)

    def part1(self):
        return self.find_pass(self.seed, self.start, self.length)

    def part2(self):
        fun = 100_000_000_000_000

        result = ""
        for i in range(0, self.length):
            result += self.at_position(self.start+fun+i, self.length)

        return result
