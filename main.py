from core.simulation_kernel.simulator import Simulator
from core.graph_engine.territory_control import TerritoryControl
from analytics.centrality_analysis import CentralityAnalyzer
from analytics.collapse_analysis import CollapseAnalyzer
from analytics.community_detection import CommunityDetector
from analytics.influence_propagation import InfluencePropagator
from economics.black_market import BlackMarket
from visualization.graph_visualizer import GraphVisualizer


def main():

    print("\n===== UNDERWORLD_OS INITIALIZING =====\n")

    sim = Simulator(num_criminals=5, num_police=2, ticks=5)
    sim.setup()
    sim.run()
    sim.report()

    graph = sim.get_graph()

    territory = TerritoryControl()
    for agent in sim.criminal_agents:
        territory.claim(agent.current_location, agent.name)
    territory.display_map()

    market = BlackMarket()
    market.fluctuate_prices()
    market.display_prices()
    for agent in sim.criminal_agents:
        market.trade(agent, "drugs", random.randint(1, 3))

    CentralityAnalyzer.analyze(graph)
    CollapseAnalyzer.analyze(graph)
    CommunityDetector.analyze(graph)

    top_district = max(graph.nodes, key=lambda n: graph.nodes[n]["economic_value"])
    InfluencePropagator.propagate(graph, top_district)

    GraphVisualizer.show(graph)


if __name__ == "__main__":
    import random
    main()
