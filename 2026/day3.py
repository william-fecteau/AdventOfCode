import numpy as np
from utils.aoc_utils import AOCDay

class Day3(AOCDay):
    def common(self):
        self.map = np.array([[*line] for line in self.inputData])
        print(self.map)

    def is_square_pattern(self, idx, size, include_rotation=False):
        i, j = idx
        jmp = size-1

        all_checks = []
        if not include_rotation:
            all_checks.append([(i, j), (i, j+jmp), (i+jmp, j+jmp), (i+jmp, j)])
        else:
            for r in range(0, size-1):
                all_checks.append([(i, j+r), (i+r, j+jmp), (i+jmp, j+jmp-r), (i+jmp-r, j)])

        count = 0

        for check in all_checks:
            results = []
            for (check_i, check_j) in check:
                if check_i < 0 or check_i >= self.map.shape[0] or check_j < 0 or check_j >= self.map.shape[1]:
                    results.append(0)
                    break
                
                results.append(self.map[check_i, check_j])
        
            count += all(r == "#" for r in results)
        
        return count

    def part1(self):
        n = self.map.shape[0] # n = m
        
        tree_idxs = np.argwhere(self.map == "#")

        count = 0
        for size in range(2, n+1):
            for idx in tree_idxs:
                count += self.is_square_pattern(idx, size)
        
        return count

    def part2(self):
        n = self.map.shape[0] # n = m
        
        # This is nasty, but it works, idc
        count = 0
        for size in range(2, n+1):
            for i in range(self.map.shape[0]):
                for j in range(self.map.shape[1]):
                    count += self.is_square_pattern([i, j], size, include_rotation=True)
        
        return count
    

