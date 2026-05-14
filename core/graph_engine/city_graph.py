import networkx as nx
import random


class CityGraph:

    def __init__(self):
        self.city = nx.Graph()

    def generate_city(self):

        districts = [
            "Downtown",
            "Harbor",
            "OldTown",
            "Industrial",
            "EastSide",
            "WestEnd",
            "FinancialCore",
            "ShadowMarket"
        ]

        for district in districts:

            self.city.add_node(
                district,
                danger_level=random.randint(1, 10),
                police_presence=random.randint(1, 10),
                economic_value=random.randint(50, 500)
            )

        connections = [
            ("Downtown", "FinancialCore"),
            ("Downtown", "EastSide"),
            ("Harbor", "Industrial"),
            ("OldTown", "ShadowMarket"),
            ("EastSide", "Industrial"),
            ("WestEnd", "Downtown"),
            ("FinancialCore", "Harbor"),
            ("ShadowMarket", "Industrial")
        ]

        for a, b in connections:

            self.city.add_edge(
                a,
                b,
                traffic=random.randint(1, 10)
            )

    def get_graph(self):
        return self.city