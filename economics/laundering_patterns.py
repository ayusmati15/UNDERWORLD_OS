import random


class LaunderingDetector:

    @staticmethod
    def generate_transactions(agents, num_transactions=10):
        transactions = []
        for _ in range(num_transactions):
            sender = random.choice(agents)
            receiver = random.choice(agents)
            if sender == receiver:
                continue
            amount = random.randint(100, 1000)
            transactions.append((sender.name, receiver.name, amount))
        return transactions

    @staticmethod
    def detect_cycles(transactions):
        graph = {}
        for sender, receiver, _ in transactions:
            graph.setdefault(sender, []).append(receiver)

        suspicious = []
        for start in graph:
            visited = set()
            stack = [start]
            while stack:
                node = stack.pop()
                if node in visited:
                    continue
                visited.add(node)
                for neighbor in graph.get(node, []):
                    if neighbor == start:
                        suspicious.append(start)
                    else:
                        stack.append(neighbor)

        print("\n===== LAUNDERING PATTERN DETECTION =====\n")
        print(f"Suspicious cyclical actors: {set(suspicious)}")
        return set(suspicious)
