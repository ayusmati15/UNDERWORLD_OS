import random


class EventScheduler:

    def __init__(self, territory_control=None, state_tracker=None):
        self.tick = 0
        self.log = []
        self.territory_control = territory_control
        self.state_tracker = state_tracker

    def run(self, graph, criminal_agents, police_agents=None, ticks=5):
        for t in range(ticks):
            self.tick += 1
            self._run_tick(graph, criminal_agents, police_agents)

    def _run_tick(self, graph, criminal_agents, police_agents):
        print(f"\n===== TICK {self.tick} =====")

        before = None
        if self.state_tracker:
            before = self.state_tracker.snapshot(self.tick, criminal_agents)

        for agent in criminal_agents:
            agent.expand_influence()

            if random.random() < 0.2:
                agent.choose_location(graph)
                self.log.append(f"Tick {self.tick}: {agent.name} relocated")

            if self.territory_control:
                claimed = agent.expand_territory(graph, self.territory_control)
                if claimed:
                    self.log.append(
                        f"Tick {self.tick}: {agent.name} expanded into {claimed}"
                    )

        if self.state_tracker and before:
            self.state_tracker.diff(self.tick, before, criminal_agents)

        if police_agents:
            for cop in police_agents:
                cop.choose_target(graph)
                cop.crack_down(graph)
                self.log.append(
                    f"Tick {self.tick}: {cop.name} raided {cop.assigned_district}"
                )

    def print_log(self):
        print("\n===== EVENT LOG =====\n")
        for entry in self.log:
            print(entry)
