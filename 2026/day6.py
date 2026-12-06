from utils.aoc_utils import AOCDay
import networkx as nx
import itertools

class Day6(AOCDay):
    def common(self):
        self.graph = nx.Graph()

        for line in self.inputData:
            left, right = line.split("-")
            right_connections = right.split(",")

            for conn in right_connections:
                self.graph.add_edge(int(left), int(conn))

    def part1(self):
        G = self.graph.copy()
        while G.__len__() > 1:
            nodes_to_remove = []
            for node in G.nodes:
                if G.degree[node] < 4: # type: ignore
                    nodes_to_remove.append(node)
            
            G.remove_nodes_from(nodes_to_remove)
        
        self.center = list(G)[0]
        return self.center

    def manhattan(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def pos(self, unknown_id, n):
        corner_a, corner_b = self.pair
        dA = len(nx.shortest_path(self.graph, source=unknown_id, target=corner_a))
        dB = len(nx.shortest_path(self.graph, source=unknown_id, target=corner_b))

        x = (dB - dA - n + 1) // -2
        y = dA - 1 - x

        return x, y

    def orient(self, point, swap, flip_x, flip_y):
        x, y = point
        if swap:
            x, y = y, x
        if flip_x:
            x = -x
        if flip_y:
            y = -y
        return x, y

    def part2(self):
        corners = [n for n, d in self.graph.degree() if d == 2] # type: ignore
        smallest_dist = 999999999999
        for i in range(0, 4):
            for j in range(0, 4):
                if i == j:
                    continue
                path = nx.shortest_path(self.graph, target=corners[i], source=corners[j])
                if len(path) < smallest_dist:
                    smallest_dist = len(path)
                    self.pair = (corners[i], corners[j])

        knowns = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

        rotations = itertools.product([False, True], repeat=3) # 8 possible rotations
        for swap, flip_x, flip_y in rotations:
            local_corner_1 = self.pos(1, smallest_dist)
            local_x1, local_y1 = self.orient(local_corner_1, swap, flip_x, flip_y)

            known_x1, known_y1 = knowns[1]
            offset_x, offset_y = known_x1 - local_x1, known_y1 - local_y1

            def infer_pos(node_id):
                local = self.pos(node_id, smallest_dist)
                x, y = self.orient(local, swap, flip_x, flip_y)
                return (x + offset_x, y + offset_y)

            if infer_pos(2) == knowns[2] and infer_pos(3) == knowns[3]:
                x, y = infer_pos(2026)
                return f"{x},{y}"
        
        raise Exception("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa")





