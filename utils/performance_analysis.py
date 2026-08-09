import time
from core.graph_engine.city_graph import CityGraph
from agents.criminal.criminal_agent import CriminalAgent


class PerformanceAnalyzer:

    @staticmethod
    def benchmark_agent_scaling(agent_counts=(5, 25, 50, 100, 250)):
        print("\n===== PERFORMANCE ANALYSIS: AGENT SCALING =====\n")
        results = []

        for count in agent_counts:
            city = CityGraph()
            city.generate_city()
            graph = city.get_graph()

            agents = [CriminalAgent(f"Syndicate_{i+1}") for i in range(count)]

            start = time.perf_counter()
            for agent in agents:
                agent.choose_location(graph)
                agent.expand_influence()
            elapsed = time.perf_counter() - start

            rate = count / elapsed if elapsed > 0 else float("inf")
            results.append((count, elapsed, rate))
            print(f"Agents: {count:>4} | Time: {elapsed:.6f}s | "
                  f"Throughput: {rate:.1f} agents/sec")

        return results

    @staticmethod
    def benchmark_tick_loop(scheduler, graph, agents, police_agents, ticks=5):
        print("\n===== PERFORMANCE ANALYSIS: TICK LOOP =====\n")
        start = time.perf_counter()
        scheduler.run(graph, agents, police_agents, ticks=ticks)
        elapsed = time.perf_counter() - start

        tick_rate = ticks / elapsed if elapsed > 0 else float("inf")
        print(f"Ticks: {ticks} | Time: {elapsed:.6f}s | "
              f"Throughput: {tick_rate:.2f} ticks/sec")
        return elapsed, tick_rate
