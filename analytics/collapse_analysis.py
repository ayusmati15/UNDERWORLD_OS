import networkx as nx


class CollapseAnalyzer:

    @staticmethod
    def analyze(graph):
        original_components = nx.number_connected_components(graph)
        centrality = nx.betweenness_centrality(graph)
        top_node = max(centrality, key=centrality.get)

        test_graph = graph.copy()
        test_graph.remove_node(top_node)
        new_components = nx.number_connected_components(test_graph)

        print("\n===== NETWORK COLLAPSE ANALYSIS =====\n")
        print(f"Most critical district: {top_node}")
        print(f"Components before removal: {original_components}")
        print(f"Components after removal: {new_components}")

        if new_components > original_components:
            print("Removing this district fragments the network!")
        else:
            print("Network remains connected without this district.")
