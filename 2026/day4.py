import copy
from utils.aoc_utils import AOCDay
import itertools

class Day4(AOCDay):
    def common(self):
        pass

    # Keeping this as a relic because its funny for part 1 :)
    # def check_line(self, line):
    #     letter_set = set([c for c in line if c != "?"])
    #     if len(letter_set) == 0:
    #         return 1

    #     for i in range(len(letter_set), len(line)+1):
    #         all_combinations = itertools.product(letter_set, repeat=i)

    #         for comb in all_combinations:
    #             valid = True

    #             for c1, c2 in zip(line, itertools.cycle(comb)):
    #                 if c1 != '?' and c1 != c2:
    #                     valid = False
    #                     break
                
    #             if valid:
    #                 return i
                
    #     raise Exception("sum thin wong")
        
    def check_line(self, line):
        letter_set = set([c for c in line if c != "?"])

        min_len = len(letter_set)
        if min_len <= 1:
            return 1
            
        for i in range(min_len, len(line)+1):
            current_seq = ['?']*i

            deducted_line = copy.copy([c for c in line])

            j = 0
            valid = True
            for _ in range(len(line)):
                c1 = deducted_line[j]
                c2 = current_seq[j % len(current_seq)]

                if c2 == "?" and c1 != "?":
                    current_seq[j % len(current_seq)] = c1
                if c2 != "?" and c1 == "?":
                    deducted_line[j] = c2
                elif c2 != "?" and c1 != c2:
                    valid = False
                    break
                
                j += 1
                j %= len(deducted_line)
            
            if valid:
                return len(current_seq)
        
        raise Exception("sum thin wong")

    def part1(self):
        count = 0

        for line in self.inputData:
            count += self.check_line(line)

        return count

    def part2(self):
        return self.check_line("".join(self.inputData))
