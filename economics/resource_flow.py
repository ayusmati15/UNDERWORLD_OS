class ResourceFlow:

    def __init__(self):
        self.flow_log = []

    def transfer(self, graph, source, target, amount):
        if not graph.has_edge(source, target):
            return False

        graph.nodes[source]["economic_value"] -= amount
        graph.nodes[target]["economic_value"] += amount
        self.flow_log.append((source, target, amount))
        return True

    def display_flows(self):
        print("\n===== RESOURCE FLOW LOG =====\n")
        for source, target, amount in self.flow_log:
            print(f"{source} -> {target}: {amount}")
