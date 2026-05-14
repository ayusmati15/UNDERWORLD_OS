import networkx as nx


class CentralityAnalyzer:

    @staticmethod
    def analyze(graph):

        centrality = nx.betweenness_centrality(graph)

        print("\n===== MOST IMPORTANT DISTRICTS =====\n")

        sorted_nodes = sorted(
            centrality.items(),
            key=lambda x: x[1],
            reverse=True
        )

        for district, score in sorted_nodes:

            print(f"{district} --> {round(score, 3)}")