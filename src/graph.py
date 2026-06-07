import networkx as nx
import random

class Graph:
    def __init__(self):
        self.G = nx.Graph()
        self.pos = {}
        self.goals = set()
        self.path_edges = set() 

    def generate_grid(self, size=10, jitter=0.2):
        self.G.clear()
        self.pos.clear()
        self.goals.clear()

        # nodes
        for x in range(size):
            for y in range(size):
                n = (x, y)
                self.G.add_node(n)

                self.pos[n] = (
                    x + random.uniform(-jitter, jitter),
                    y + random.uniform(-jitter, jitter)
                )

        # edges
        for x in range(size):
            for y in range(size):
                w = random.uniform(0.5, 6.0)
                if x < size - 1:
                    self.G.add_edge((x, y), (x + 1, y), weight=w)
                if y < size - 1:
                    self.G.add_edge((x, y), (x, y + 1), weight=w)

    def random_goals(self, k=5):
        nodes = list(self.G.nodes)

        if len(nodes) < k:
            k = len(nodes)

        self.goals = set(random.sample(nodes, k))
        return self.goals

    def set_path(self, path):
        """Konwertuje listę węzłów na krawędzie"""
        self.path_edges = set()

        for a, b in zip(path, path[1:]):
            if self.G.has_edge(a, b):
                self.path_edges.add((a, b))
                self.path_edges.add((b, a))

    def randomize_edge_weights(self, min_w=0.5, max_w=10.0):
        for u, v, data in self.G.edges(data=True):
            mod = random.uniform(0.5, 2.0)
            w = data.get("weight", 1.0) * mod
            w = max(min_w, min(max_w, w))  # ogranicz do zakres
            w = random.uniform(min_w, max_w)  # całkowicie losowa waga
            data["weight"] = w