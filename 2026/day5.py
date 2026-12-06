import sys
from utils.aoc_utils import AOCDay
import itertools

class Day5(AOCDay):
    def common(self):
        self.buttons = self.rawData.split(" ")

    def execute_instruction(self, button: str, display_value: int) -> int:
        end = button.find("]")
        next_val = -1

        if "*" in button:
            value_int = int(button[2:end])

            next_val = display_value * value_int
        elif "/" in button:
            value_int = int(button[2:end])

            next_val = display_value // value_int
        elif "->" in button:
            a = button[1:button.find("-")]
            b = button[button.find(">")+1:-1]

            next_val = int(str(display_value).replace(a, b))
        elif "oct" in button:
            next_val = int(oct(display_value)[2:])
        elif "bksp" in button:
            if len(str(display_value)) == 1:
                next_val = 0
            else: 
                next_val = int(str(display_value)[0:-1])
        else: # Append
            value_str = button[1:end]
            if display_value == 0:
                next_val = int(value_str)
            else:
                next_val = int(str(display_value) + value_str)
        
        return next_val if len(str(next_val)) <= 4 else display_value
        
    def part1(self):
        all_button_comb = itertools.product(self.buttons, repeat=3)
        results = []

        for button_comb in all_button_comb:
            display_value = 0
            for button in button_comb:
                display_value = self.execute_instruction(button, display_value)
            
            results.append(display_value)
        
        return sum(set(results))

    def part2(self):
        explored = {0}
        stack = [0]
        while stack:
            display_value = stack.pop()
            for button in self.buttons:
                new_display_value = self.execute_instruction(button, display_value)
                if new_display_value not in explored:
                    explored.add(new_display_value)
                    stack.append(new_display_value)

        return sum(explored)