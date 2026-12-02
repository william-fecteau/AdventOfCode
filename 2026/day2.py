from utils.aoc_utils import AOCDay

class Day2(AOCDay):
    def common(self):
        self.letters = self.inputData[0]
        self.order = "roygbv"

    def dist(self, sequence):
        dist = 0
        idx = 0
        for letter in sequence:
            letter_idx = self.order.find(letter)
            dist += (letter_idx - idx - 1) % len(self.order) + 1
            idx = letter_idx

        return dist

    def part1(self):
        return self.dist(self.letters)

    def part2(self):
        remaining = list(self.letters)
        remaining.remove("r")
        rearranged = ["r"]

        for _ in range(len(remaining)):
            letter_idx = self.order.find(rearranged[-1])

            for i in range(len(self.order), 0, -1):
                target = self.order[(letter_idx + i) % len(self.order)]

                if target in remaining:
                    rearranged.append(target)
                    remaining.remove(target)
                    break

        return self.dist(rearranged)