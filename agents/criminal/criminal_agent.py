import random


class CriminalAgent:

    def __init__(self, name):
        self.name = name
        self.money = random.randint(1000, 5000)
        self.risk_appetite = round(random.uniform(0.1, 1.0), 2)
        self.influence = random.randint(1, 10)
        self.current_location = None
        self.controlled_territories = []

    def choose_location(self, graph):
        possible_locations = list(graph.nodes)
        best_location = None
        best_score = -999

        for location in possible_locations:
            data = graph.nodes[location]
            score = (
                data["economic_value"]
                - data["police_presence"] * 20
                + data["danger_level"] * 10 * self.risk_appetite
            )
            if score > best_score:
                best_score = score
                best_location = location

        self.current_location = best_location
        if best_location not in self.controlled_territories:
            self.controlled_territories.append(best_location)

    def expand_influence(self):
        growth = random.randint(1, 5)
        self.influence += growth

    def expand_territory(self, graph, territory_control):
        """Attempts to claim an adjacent district, contesting the
        incumbent if one exists. Requires enough influence to expand."""
        if self.current_location is None or self.influence < 8:
            return None

        neighbors = list(graph.neighbors(self.current_location))
        if not neighbors:
            return None

        target = random.choice(neighbors)
        owner = territory_control.get_owner(target)

        if owner == "Unclaimed":
            territory_control.claim(target, self.name)
            self.controlled_territories.append(target)
            return target

        if owner != self.name:
            won = territory_control.contest(
                target, self.name,
                challenger_influence=self.influence,
                incumbent_influence=self.influence // 2,
            )
            if won:
                self.controlled_territories.append(target)
                return target

        return None

    def display_status(self):
        print("\n--------------------------")
        print(f"Agent: {self.name}")
        print(f"Money: {self.money}")
        print(f"Influence: {self.influence}")
        print(f"Risk Appetite: {self.risk_appetite}")
        print(f"Current Location: {self.current_location}")
        print(f"Controlled Territories: {self.controlled_territories}")
