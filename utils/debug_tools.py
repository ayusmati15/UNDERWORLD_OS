class StateTracker:
    """Tracks agent state transitions across simulation ticks for debugging."""

    def __init__(self):
        self.transitions = []

    def record(self, tick, agent_name, field, old_value, new_value):
        if old_value == new_value:
            return
        self.transitions.append({
            "tick": tick,
            "agent": agent_name,
            "field": field,
            "old": old_value,
            "new": new_value,
        })

    def snapshot(self, tick, agents):
        """Capture location/influence state before mutation for diffing."""
        return {
            agent.name: {
                "location": agent.current_location,
                "influence": agent.influence,
            }
            for agent in agents
        }

    def diff(self, tick, before, agents):
        for agent in agents:
            prev = before.get(agent.name, {})
            self.record(tick, agent.name, "location",
                        prev.get("location"), agent.current_location)
            self.record(tick, agent.name, "influence",
                        prev.get("influence"), agent.influence)

    def print_log(self):
        print("\n===== STATE TRANSITION DEBUG LOG =====\n")
        for t in self.transitions:
            print(f"[Tick {t['tick']}] {t['agent']}.{t['field']}: "
                  f"{t['old']} -> {t['new']}")

    def transitions_for(self, agent_name):
        return [t for t in self.transitions if t["agent"] == agent_name]
