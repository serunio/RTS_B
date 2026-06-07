import random
import math
from solver import Solver


class Agent:
    def __init__(self, graph, speed=0.3):
        self.graph = graph
        self.solver = Solver(self.graph)

        self.last_node = (0, 0)  # start w (0,0) lub losowy węzeł
        self.next_node = None

        self.position = list(self.graph.pos[self.last_node])

        self.speed = speed
        self.progress = 0.0

        self.path = []  # kolejka węzłów do odwiedzenia

        self.compute_path()

    def _random_node(self):
        nodes = list(self.graph.G.nodes)
        if not nodes:
            raise ValueError("Graf pusty.")
        return random.choice(nodes)

    def set_path(self, nodes):
        if not nodes:
            return

        for n in nodes:
            if n not in self.graph.G:
                raise ValueError(f"Nieistniejący węzeł: {n}")

        self.path = list(nodes)
        self.graph.set_path(self.path)
        self._start_next_target()

    def _start_next_target(self):
        if not self.path:
            self.next_node = None
            return
        target = self.path[0]

        if target not in self.graph.G:
            self.next_node = None
            return

        self.next_node = target
        self.progress = 0.0
        

    def update(self, dt):
        if self.next_node is None:
            return

        x1, y1 = self.graph.pos[self.last_node]
        x2, y2 = self.graph.pos[self.next_node]

        dx = x2 - x1
        dy = y2 - y1
        dist = math.hypot(dx, dy)

        if dist == 0:
            self._finish_move()
            return

        # --- waga krawędzi ---
        data = self.graph.G.get_edge_data(self.last_node, self.next_node)
        weight = data.get("weight", 1.0) if data else 1.0

        # im większa waga, tym wolniej
        effective_speed = self.speed * weight

        step = (effective_speed * dt) / dist
        self.progress += step

        if self.progress >= 1.0:
            self._finish_move()
            return

        t = self.progress
        self.position = [
            x1 + dx * t,
            y1 + dy * t
        ]

    def _finish_move(self):
        self.path.pop(0)  # usuń aktualny cel z kolejki
        self.graph.set_path(self.path)
        self.last_node = self.next_node
        self.position = list(self.graph.pos[self.last_node])

        self.graph.goals.discard(self.last_node)

        self.progress = 0.0
        self.next_node = None
        
        self._start_next_target()
        self.compute_path()

    def neighbors(self):
        return list(self.graph.G.neighbors(self.last_node))

    def compute_path(self):
        start = self.next_node if self.next_node else self.last_node
        path = self.solver.build_path_through_goals(start, self.graph.goals)

        self.set_path(path)