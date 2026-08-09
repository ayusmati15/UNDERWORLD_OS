import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
import networkx as nx
from core.graph_engine.city_graph import CityGraph
from core.graph_engine.territory_control import TerritoryControl
from agents.criminal.criminal_agent import CriminalAgent
from agents.law_enforcement.police_agent import PoliceAgent


@pytest.fixture
def graph():
    city = CityGraph()
    city.generate_city()
    return city.get_graph()


def compute_expected_best_location(graph):
    best_location, best_score = None, -999
    for location in graph.nodes:
        data = graph.nodes[location]
        score = (data["economic_value"] - data["police_presence"] * 20
                  + data["danger_level"] * 10)
        if score > best_score:
            best_score, best_location = score, location
    return best_location


def test_city_graph_has_8_nodes(graph):
    assert graph.number_of_nodes() == 8


def test_city_graph_is_connected(graph):
    assert nx.is_connected(graph)


def test_agent_starts_with_no_location():
    agent = CriminalAgent("Test_Syndicate")
    assert agent.current_location is None


def test_agent_verify_autonomous_movement(graph):
    """Verifies the agent's choose_location decision matches the
    independently computed optimal district (validates the heuristic)."""
    agent = CriminalAgent("Test_Syndicate")
    agent.choose_location(graph)

    assert agent.current_location is not None
    assert agent.current_location in graph.nodes
    assert agent.current_location == compute_expected_best_location(graph)


def test_agent_influence_expansion_is_monotonic():
    agent = CriminalAgent("Test_Syndicate")
    initial = agent.influence
    agent.expand_influence()
    assert agent.influence > initial


def test_police_agent_reduces_danger_level(graph):
    cop = PoliceAgent("Unit_1")
    cop.choose_target(graph)
    district = cop.assigned_district
    danger_before = graph.nodes[district]["danger_level"]

    cop.crack_down(graph)

    assert graph.nodes[district]["danger_level"] <= danger_before
    assert graph.nodes[district]["police_presence"] >= 0


def test_territory_claim_is_exclusive():
    territory = TerritoryControl()
    assert territory.claim("Downtown", "Syndicate_1") is True
    assert territory.claim("Downtown", "Syndicate_2") is False
    assert territory.get_owner("Downtown") == "Syndicate_1"


def test_territory_contest_transfers_to_stronger_agent():
    territory = TerritoryControl()
    territory.claim("Downtown", "Syndicate_1")
    result = territory.contest("Downtown", "Syndicate_2",
                                 challenger_influence=50,
                                 incumbent_influence=10)
    assert result is True
    assert territory.get_owner("Downtown") == "Syndicate_2"


def test_territory_contest_fails_against_stronger_incumbent():
    territory = TerritoryControl()
    territory.claim("Downtown", "Syndicate_1")
    result = territory.contest("Downtown", "Syndicate_2",
                                 challenger_influence=5,
                                 incumbent_influence=50)
    assert result is False
    assert territory.get_owner("Downtown") == "Syndicate_1"
