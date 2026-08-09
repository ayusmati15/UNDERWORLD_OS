import random


class InfluencePropagator:

    @staticmethod
    def propagate(graph, source_district, initial_strength=10, decay=0.3, steps=3):
        influence = {node: 0 for node in graph.nodes}
        influence[source_district] = initial_strength

        for step in range(steps):
            new_influence = influence.copy()
            for node in graph.nodes:
                if influence[node] <= 0:
                    continue
                for neighbor in graph.neighbors(node):
                    spread = influence[node] * (1 - decay)
                    new_influence[neighbor] += spread * random.uniform(0.5, 1.0)
            influence = new_influence

        return influence

    @staticmethod
    def propagate_from_agents(graph, agents, decay=0.3, steps=3):
        """Propagates each agent's real in-simulation influence outward
        from their actual current_location, then aggregates per district."""
        print("\n===== INFLUENCE PROPAGATION (LIVE AGENT STATE) =====\n")

        district_totals = {node: 0.0 for node in graph.nodes}

        for agent in agents:
            if agent.current_location is None:
                continue
            spread = InfluencePropagator.propagate(
                graph, agent.current_location,
                initial_strength=agent.influence,
                decay=decay, steps=steps,
            )
            for district, value in spread.items():
                district_totals[district] += value

        for district, value in sorted(district_totals.items(), key=lambda x: -x[1]):
            print(f"{district} --> {round(value, 2)}")

        return district_totals
