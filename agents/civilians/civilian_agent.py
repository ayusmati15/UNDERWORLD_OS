import random


class CivilianAgent:

    def __init__(self, name):
        self.name = name
        self.fear_level = random.randint(1, 10)
        self.current_location = None

    def choose_location(self, graph):
        possible_locations = list(graph.nodes)
        best_location = None
        best_score = -999

        for location in possible_locations:
            data = graph.nodes[location]
            score = (
                data["economic_value"]
                + data["police_presence"] * 10
                - data["danger_level"] * 15
            )
            if score > best_score:
                best_score = score
                best_location = location

        self.current_location = best_location

    def react_to_danger(self, graph):
        data = graph.nodes[self.current_location]
        self.fear_level += data["danger_level"] // 2
        self.fear_level = min(self.fear_level, 10)

    def display_status(self):
        print("\n--------------------------")
        print(f"Civilian: {self.name}")
        print(f"Fear Level: {self.fear_level}")
        print(f"Current Location: {self.current_location}")
