import numpy as np
from utils.aoc_utils import AOCDay
import re

class Day7(AOCDay):
    def common(self):
        regAbsolute = r"^(\w.*) is at (\d.*),(\d.*)$"
        regRelative = r"^(\w.*) is ([+-]\d.*),([+-]\d.*) from (\w.*)$"
        regBetween = r"^(\w.*) is between (\w.*) and (\w.*)$"

        self.abs = {}
        self.rels = []
        self.bet = []

        for line in self.inputData:
            match = re.match(regAbsolute, line)
            if match:
                name = match.group(1)
                x, y = int(match.group(2)), int(match.group(3))
                self.abs[name] = np.array([x, y])
                continue

            match = re.match(regRelative, line)
            if match:
                name = match.group(1)
                dx, dy = int(match.group(2)), int(match.group(3))
                rel_to = match.group(4)
                self.rels.append((name, rel_to, np.array([dx, dy])))
                continue

            match = re.match(regBetween, line)
            if match:
                name = match.group(1)
                bet1 = match.group(2)
                bet2 = match.group(3)
                self.bet.append((name, bet1, bet2))
                continue

    def find(self, target):
        while target not in self.abs:
            for name, rel_to, diff in self.rels:
                if rel_to in self.abs:
                    self.abs[name] = self.abs[rel_to] + diff
                if name in self.abs:
                    self.abs[rel_to] = self.abs[name] - diff

            for name, bet1, bet2 in self.bet:
                n = self.abs.get(name)
                b1 = self.abs.get(bet1)
                b2 = self.abs.get(bet2)

                if n is not None and b1 is not None:
                    self.abs[bet2] = 2*n-b1
                elif n is not None and b2 is not None:
                    self.abs[bet1] = 2*n-b2
                elif b1 is not None and b2 is not None:
                    self.abs[name] = (b1+b2)//2

        return self.abs[target]

    def part1(self):
        res = self.find("SHOVEL")
        return f"{res[0]},{res[1]}"
        
    def part2(self):
        res = self.find("X")
        return f"{res[0]},{res[1]}"
