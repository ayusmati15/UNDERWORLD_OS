from core.graph_engine.city_graph import CityGraph
from core.scheduler.event_scheduler import EventScheduler
from agents.criminal.criminal_agent import CriminalAgent
from agents.law_enforcement.police_agent import PoliceAgent


class Simulator:

    def __init__(self, num_criminals=5, num_police=2, ticks=5):
        self.num_criminals = num_criminals
        self.num_police = num_police
        self.ticks = ticks
        self.graph = None
        self.criminal_agents = []
        self.police_agents = []
        self.scheduler = EventScheduler()

    def setup(self):
        city = CityGraph()
        city.generate_city()
        self.graph = city.get_graph()

        self.criminal_agents = [
            CriminalAgent(f"Syndicate_{i+1}") for i in range(self.num_criminals)
        ]
        for agent in self.criminal_agents:
            agent.choose_location(self.graph)

        self.police_agents = [
            PoliceAgent(f"Unit_{i+1}") for i in range(self.num_police)
        ]

    def run(self):
        self.scheduler.run(
            self.graph,
            self.criminal_agents,
            self.police_agents,
            ticks=self.ticks,
        )

    def report(self):
        for agent in self.criminal_agents:
            agent.display_status()
        for cop in self.police_agents:
            cop.display_status()
        self.scheduler.print_log()

    def get_graph(self):
        return self.graph
