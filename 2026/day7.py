import numpy as np
from utils.aoc_utils import AOCDay
import re
from scipy.linalg import lstsq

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

        print("BEFORE", len(self.rels), len(self.bet))

    def find(self, target):
        current_count = len(self.abs)
        while target not in self.abs:
            to_remove = []
            for i, (name, rel_to, diff) in enumerate(self.rels):
                if rel_to in self.abs:
                    self.abs[name] = self.abs[rel_to] + diff
                    to_remove.append(i)
                if name in self.abs:
                    self.abs[rel_to] = self.abs[name] - diff
                    to_remove.append(i)

            for i in sorted(set(to_remove), reverse=True):
                del self.rels[i]

            to_remove = []
            for i, (name, bet1, bet2) in enumerate(self.bet):
                n = self.abs.get(name)
                b1 = self.abs.get(bet1)
                b2 = self.abs.get(bet2)

                if n is not None and b1 is not None:
                    self.abs[bet2] = 2*n-b1
                    to_remove.append(i)
                elif n is not None and b2 is not None:
                    self.abs[bet1] = 2*n-b2
                    to_remove.append(i)
                elif b1 is not None and b2 is not None:
                    self.abs[name] = (b1+b2)//2
                    to_remove.append(i)

            
            for i in sorted(set(to_remove), reverse=True):
                del self.bet[i]

            if current_count == len(self.abs):
                break

            current_count = len(self.abs)

        return self.abs.get(target)

    def part1(self):
        res = self.find("SHOVEL")
        return f"{res[0]},{res[1]}" # type: ignore
        
    def part2(self):
        print("AFTER", len(self.rels), len(self.bet))

        labels = {l: i for i, l in enumerate(self.abs.keys())}
        n = len(self.abs.keys())

        for name, rel_to, diff in self.rels:
            if name not in labels:
                labels[name] = n
                n+=1
            if rel_to not in labels:
                labels[rel_to] = n
                n+=1

        for name, bet1, bet2 in self.bet:
            if name not in labels:
                labels[name] = n
                n+=1
            if bet1 not in labels:
                labels[bet1] = n
                n+=1
            if bet2 not in labels:
                labels[bet2] = n
                n+=1


        A = []
        b = []

        for k, val in self.abs.items():
            idx = labels[k]

            a = np.zeros(n)
            a[idx] = 1
            A.append(a)

            b.append(val)

        for name, rel_to, diff in self.rels:
            idx_name = labels[name]
            idx_rel_to = labels[rel_to]

            a = np.zeros(n)
            a[idx_name] = 1
            a[idx_rel_to] = -1
            A.append(a)

            b.append(diff)

        for name, bet1, bet2 in self.bet:
            idx_name = labels[name]
            idx_bet1 = labels[bet1]
            idx_bet2 = labels[bet2]

            a = np.zeros(n)
            a[idx_name] = -2
            a[idx_bet1] = 1
            a[idx_bet2] = 1
            A.append(a)

            b.append([0,0])

        A = np.array(A)
        b = np.array(b)

        sol, _, _, _ = lstsq(A, b) # type: ignore

        res = np.rint(sol[labels["X"]]).astype(int)
        return f"{res[0]},{res[1]}"





