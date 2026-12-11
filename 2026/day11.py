from utils.aoc_utils import AOCDay
import re

class Day11(AOCDay):
    def common(self):
        self.instrAdd = r"acc = acc \+ (-?\d*)(?: if (acc [<>] -?\d*))?"
        self.instrSub = r"acc = (-?\d*) - acc(?: if (acc [<>] -?\d*))?"

    def part1(self):


        acc = 2026
        for line in self.inputData:
            if len(line) == 0:
                continue

            match = re.match(self.instrAdd, line)
            if match:
                conditionStr = match.group(2)
                if (conditionStr and eval(conditionStr)) or not conditionStr:
                    acc += int(match.group(1))
            
            match = re.match(self.instrSub, line)
            if match:
                conditionStr = match.group(2)
                if (conditionStr and eval(conditionStr)) or not conditionStr:
                    acc = int(match.group(1)) - acc

        return acc


    def part2(self):
        all_possible_accs = [set([2026])]
        for i, line in enumerate(self.inputData[::-1]):
            current_accs = all_possible_accs[i]
            possible = set()

            for acc in current_accs:
                match = re.match(self.instrAdd, line)
                if match:
                    conditionStr = match.group(2)
                    target_acc = acc - int(match.group(1)) 

                    if conditionStr:
                        if not eval(conditionStr):
                            possible.add(acc) 

                        if eval(conditionStr.replace("acc", "target_acc")):
                            possible.add(target_acc)
                    else:
                        possible.add(target_acc)
                
                match = re.match(self.instrSub, line)
                if match:
                    conditionStr = match.group(2)
                    target_acc = int(match.group(1)) - acc

                    if conditionStr:
                        if not eval(conditionStr):
                            possible.add(acc) 

                        if eval(conditionStr.replace("acc", "target_acc")):
                            possible.add(target_acc)
                    else:
                        possible.add(target_acc)
                
            print(possible)
            all_possible_accs.append(possible)

        print(all_possible_accs)  
        return len(all_possible_accs[-1])


            


