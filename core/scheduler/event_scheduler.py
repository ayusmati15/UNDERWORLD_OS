import random


class EventScheduler:

    def __init__(self):
        self.tick = 0
        self.log = []

    def run(self, graph, criminal_agents, police_agents=None, ticks=5):
        for t in range(ticks):
            self.tick += 1
            self._run_tick(graph, criminal_agents, police_agents)

    def _run_tick(self, graph, criminal_agents, police_agents):
        print(f"\n===== TICK {self.tick} =====")

        for agent in criminal_agents:
            agent.expand_influence()
            if random.random() < 0.2:
                agent.choose_location(graph)
                self.log.append(f"Tick {self.tick}: {agent.name} relocated")

        if police_agents:
            for cop in police_agents:
                cop.choose_target(graph)
                cop.crack_down(graph)
                self.log.append(f"Tick {self.tick}: {cop.name} raided {cop.assigned_district}")

    def print_log(self):
        print("\n===== EVENT LOG =====\n")
        for entry in self.log:
            print(entry)
