import random


class CriminalAgent:

    def __init__(self, name):

        self.name = name

        self.money = random.randint(1000, 5000)

        self.risk_appetite = round(random.uniform(0.1, 1.0), 2)

        self.influence = random.randint(1, 10)

        self.current_location = None

    def choose_location(self, graph):

        possible_locations = list(graph.nodes)

        best_location = None

        best_score = -999

        for location in possible_locations:

            data = graph.nodes[location]

            score = (
                data["economic_value"]
                - data["police_presence"] * 20
                + data["danger_level"] * 10
            )

            if score > best_score:

                best_score = score

                best_location = location

        self.current_location = best_location

    def expand_influence(self):

        growth = random.randint(1, 5)

        self.influence += growth

    def display_status(self):

        print("\n--------------------------")

        print(f"Agent: {self.name}")

        print(f"Money: {self.money}")

        print(f"Influence: {self.influence}")

        print(f"Risk Appetite: {self.risk_appetite}")

        print(f"Current Location: {self.current_location}")
