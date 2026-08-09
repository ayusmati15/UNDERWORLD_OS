import random


class PoliceAgent:

    def __init__(self, name):
        self.name = name
        self.budget = random.randint(2000, 6000)
        self.aggression = round(random.uniform(0.1, 1.0), 2)
        self.assigned_district = None

    def choose_target(self, graph):
        possible_locations = list(graph.nodes)
        best_location = None
        best_score = -999

        for location in possible_locations:
            data = graph.nodes[location]
            score = data["danger_level"] * 10 - data["police_presence"] * 5
            if score > best_score:
                best_score = score
                best_location = location

        self.assigned_district = best_location

    def crack_down(self, graph):
        if self.assigned_district is None:
            return
        graph.nodes[self.assigned_district]["police_presence"] += int(
            self.aggression * 5
        )
        graph.nodes[self.assigned_district]["danger_level"] = max(
            1, graph.nodes[self.assigned_district]["danger_level"] - 2
        )

    def display_status(self):
        print("\n--------------------------")
        print(f"Police Unit: {self.name}")
        print(f"Budget: {self.budget}")
        print(f"Aggression: {self.aggression}")
        print(f"Assigned District: {self.assigned_district}")
