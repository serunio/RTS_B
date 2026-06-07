import networkx as nx

class Solver:
    def __init__(self, graph):
        self.graph = graph

    def build_path_through_goals(self, start, goals):
        goals = list(goals)
        remaining = set(goals)

        path = []
        current = start

        while remaining:
            best_goal = None
            best_cost = float("inf")
            best_subpath = None

            for g in remaining:
                try:
                    subpath = nx.shortest_path(
                        self.graph.G,
                        current,
                        g,
                        weight=lambda u, v, d: 1.0 / d.get("weight", 1.0),
                        method="dijkstra"
                    )
                    cost = nx.shortest_path_length(
                        self.graph.G,
                        current,
                        g,
                        weight=lambda u, v, d: 1.0 / d.get("weight", 1.0),
                    )
                except nx.NetworkXNoPath:
                    continue

                if cost < best_cost:
                    best_cost = cost
                    best_goal = g
                    best_subpath = subpath

            if best_goal is None:
                break

            if path:
                path.extend(best_subpath[1:])
            else:
                path.extend(best_subpath)

            current = best_goal
            remaining.remove(best_goal)

        return path