import math
import numpy as np
import networkx as nx
from utils.aoc_utils import AOCDay


class Day10(AOCDay):
    def common(self):
        self.regions = []

        region = []
        for line in self.inputData:
            if len(line) == 0:
                if len(region) > 0:
                    self.regions.append(np.array(region))
                region = []
                continue

            region.append([c for c in line])

        self.regions.append(np.array(region))

    def build_graph(self, i, j, region):
        explored = set()
        stack = [(i, j, 0)]

        while stack:
            s_i, s_j, step = stack.pop()
            if region[s_i, s_j] == "@":
                return step

            moves = [(s_i+1,s_j),(s_i-1,s_j),(s_i,s_j+1),(s_i,s_j-1)]
            for m_i, m_j in moves:
                if (m_i,m_j) not in explored and (region[m_i,m_j] == "." or region[m_i,m_j] == "@"):
                    explored.add((m_i,m_j))
                    stack.append((m_i,m_j,step+1))

        raise Exception("Sum tin wong")


    def part1(self):
        results = []
        for region in self.regions:
            goals = np.argwhere(region == "S")
            region_instructions = 0

            for goal_i, goal_j in goals:
                region_instructions += self.build_graph(goal_i, goal_j, region)

            results.append(region_instructions)

        return math.prod(results)

    def part2(self):
        return 0
