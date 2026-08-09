class TerritoryControl:

    def __init__(self):
        self.control_map = {}

    def claim(self, district, agent_name):
        current = self.control_map.get(district)

        if current is None:
            self.control_map[district] = agent_name
            return True

        return False

    def contest(self, district, challenger_name, challenger_influence, incumbent_influence):
        if challenger_influence > incumbent_influence:
            self.control_map[district] = challenger_name
            return True
        return False

    def get_owner(self, district):
        return self.control_map.get(district, "Unclaimed")

    def display_map(self):
        print("\n===== TERRITORY CONTROL =====\n")
        for district, owner in self.control_map.items():
            print(f"{district} --> {owner}")
