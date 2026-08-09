import random


class InfluencePropagator:

    @staticmethod
    def propagate(graph, source_district, initial_strength=10, decay=0.3, steps=3):
        influence = {node: 0 for node in graph.nodes}
        influence[source_district] = initial_strength

        print("\n===== INFLUENCE PROPAGATION =====\n")

        for step in range(steps):
            new_influence = influence.copy()
            for node in graph.nodes:
                if influence[node] <= 0:
                    continue
                for neighbor in graph.neighbors(node):
                    spread = influence[node] * (1 - decay)
                    new_influence[neighbor] += spread * random.uniform(0.5, 1.0)
            influence = new_influence

        for district, value in sorted(influence.items(), key=lambda x: -x[1]):
            print(f"{district} --> {round(value, 2)}")

        return influence
