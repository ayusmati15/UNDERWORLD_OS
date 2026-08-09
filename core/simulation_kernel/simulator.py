from core.graph_engine.city_graph import CityGraph
from core.graph_engine.territory_control import TerritoryControl
from core.scheduler.event_scheduler import EventScheduler
from agents.criminal.criminal_agent import CriminalAgent
from agents.law_enforcement.police_agent import PoliceAgent
from utils.debug_tools import StateTracker


class Simulator:

    def __init__(self, num_criminals=5, num_police=2, ticks=5):
        self.num_criminals = num_criminals
        self.num_police = num_police
        self.ticks = ticks
        self.graph = None
        self.criminal_agents = []
        self.police_agents = []
        self.territory_control = TerritoryControl()
        self.state_tracker = StateTracker()
        self.scheduler = EventScheduler(
            territory_control=self.territory_control,
            state_tracker=self.state_tracker,
        )

    def setup(self):
        city = CityGraph()
        city.generate_city()
        self.graph = city.get_graph()

        self.criminal_agents = [
            CriminalAgent(f"Syndicate_{i+1}") for i in range(self.num_criminals)
        ]
        for agent in self.criminal_agents:
            agent.choose_location(self.graph)
            self.territory_control.claim(agent.current_location, agent.name)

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
        self.state_tracker.print_log()
        self.territory_control.display_map()

    def get_graph(self):
        return self.graph
