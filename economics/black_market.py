import random


class BlackMarket:

    def __init__(self):
        self.goods = {
            "weapons": random.randint(100, 500),
            "drugs": random.randint(50, 300),
            "counterfeit": random.randint(20, 150),
        }

    def trade(self, agent, good, quantity):
        if good not in self.goods:
            return False

        cost = self.goods[good] * quantity
        if agent.money < cost:
            return False

        agent.money -= cost
        agent.influence += quantity // 2
        return True

    def fluctuate_prices(self):
        for good in self.goods:
            change = random.uniform(-0.15, 0.15)
            self.goods[good] = max(1, int(self.goods[good] * (1 + change)))

    def display_prices(self):
        print("\n===== BLACK MARKET PRICES =====\n")
        for good, price in self.goods.items():
            print(f"{good}: {price}")
