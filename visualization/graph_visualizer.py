import matplotlib.pyplot as plt
import networkx as nx


class GraphVisualizer:

    @staticmethod
    def show(graph):

        plt.figure(figsize=(10, 8))

        pos = nx.spring_layout(graph)

        nx.draw(
            graph,
            pos,
            with_labels=True,
            node_size=3000,
            font_size=10
        )

        plt.title("UNDERWORLD_OS : City Network")

        plt.show()