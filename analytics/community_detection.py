import networkx as nx
from networkx.algorithms.community import greedy_modularity_communities


class CommunityDetector:

    @staticmethod
    def analyze(graph):
        communities = greedy_modularity_communities(graph)

        print("\n===== CRIMINAL ALLIANCE CLUSTERS =====\n")
        for i, community in enumerate(communities):
            print(f"Cluster {i+1}: {sorted(community)}")
