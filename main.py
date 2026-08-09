import random
from core.simulation_kernel.simulator import Simulator
from analytics.centrality_analysis import CentralityAnalyzer
from analytics.collapse_analysis import CollapseAnalyzer
from analytics.community_detection import CommunityDetector
from analytics.influence_propagation import InfluencePropagator
from economics.black_market import BlackMarket
from visualization.graph_visualizer import GraphVisualizer
from utils.performance_analysis import PerformanceAnalyzer


def main():

    print("\n===== UNDERWORLD_OS INITIALIZING =====\n")

    sim = Simulator(num_criminals=5, num_police=2, ticks=5)
    sim.setup()
    sim.run()
    sim.report()

    graph = sim.get_graph()

    market = BlackMarket()
    market.fluctuate_prices()
    market.display_prices()
    for agent in sim.criminal_agents:
        market.trade(agent, "drugs", random.randint(1, 3))

    CentralityAnalyzer.analyze(graph)
    CollapseAnalyzer.analyze(graph)
    CommunityDetector.analyze(graph)
    InfluencePropagator.propagate_from_agents(graph, sim.criminal_agents)

    PerformanceAnalyzer.benchmark_agent_scaling()
    PerformanceAnalyzer.benchmark_tick_loop(
        sim.scheduler, graph, sim.criminal_agents, sim.police_agents, ticks=5
    )

    GraphVisualizer.show(graph)


if __name__ == "__main__":
    main()
