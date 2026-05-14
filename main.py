from core.graph_engine.city_graph import CityGraph

from agents.criminal.criminal_agent import CriminalAgent

from analytics.centrality_analysis import CentralityAnalyzer

from visualization.graph_visualizer import GraphVisualizer


def main():

    print("\n===== UNDERWORLD_OS INITIALIZING =====\n")

    city_system = CityGraph()

    city_system.generate_city()

    graph = city_system.get_graph()

    agents = []

    for i in range(5):

        agent = CriminalAgent(f"Syndicate_{i+1}")

        agent.choose_location(graph)

        agent.expand_influence()

        agents.append(agent)

    for agent in agents:

        agent.display_status()

    CentralityAnalyzer.analyze(graph)

    GraphVisualizer.show(graph)


if __name__ == "__main__":

    main()