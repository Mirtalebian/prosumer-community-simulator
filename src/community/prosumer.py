"""Prosumer agent: one house in the community.

Based on Prof. Huang's L2: each prosumer is a self-interested agent with
an attitude toward money (mu, between 0 and 1). It first balances itself
with its own PV, then offers its leftover energy (or asks for missing
energy) at a price that depends on mu.
"""


class Prosumer:
    """One house that can produce (PV) and consume electricity."""

    def __init__(self, pid, bus, circle, kwp, mu):
        self.pid = pid        # id number of the prosumer
        self.bus = bus        # connection point in the grid (neighbourhood)
        self.circle = circle  # social circle (1 to 5, as in Huang L2)
        self.kwp = kwp        # size of the PV system in kWp (0 = no PV)
        self.mu = mu          # attitude toward money: 0 = relaxed, 1 = greedy

    def imbalance(self, pv_kwh, load_kwh):
        """Step 1, self-balancing: e = PV - load.

        e > 0  -> extra energy, the prosumer is a seller
        e < 0  -> missing energy, the prosumer is a buyer
        """
        return pv_kwh - load_kwh

    def quote(self, side, floor, ceiling):
        """Price this prosumer asks (seller) or bids (buyer), in EUR/kWh.

        floor   = grid selling price (what the grid pays)
        ceiling = grid buying price (what the grid charges)
        A greedy prosumer (high mu) asks more when selling
        and offers less when buying.
        """
        gap = ceiling - floor
        if side == "sell":
            return floor + self.mu * gap
        return ceiling - self.mu * gap

    def make_order(self, pv_kwh, load_kwh, floor, ceiling):
        """Turn this hour's imbalance into an order for trading.

        Returns a dictionary, or None if the house is exactly balanced.
        """
        e = self.imbalance(pv_kwh, load_kwh)
        if abs(e) < 1e-9:
            return None
        side = "sell" if e > 0 else "buy"
        return {
            "id": self.pid,
            "bus": self.bus,
            "circle": self.circle,
            "side": side,
            "qty": round(abs(e), 3),
            "price": round(self.quote(side, floor, ceiling), 3),
        }


if __name__ == "__main__":
    # Small demo: four houses at 12:00 (example from our lesson)
    floor, ceiling = 0.08, 0.25

    houses = [
        Prosumer(pid=1, bus=1, circle=1, kwp=4.0, mu=0.2),
        Prosumer(pid=2, bus=1, circle=2, kwp=3.0, mu=0.6),
        Prosumer(pid=3, bus=1, circle=1, kwp=0.0, mu=0.3),
        Prosumer(pid=4, bus=1, circle=3, kwp=0.5, mu=0.6),
    ]
    pv = [2.6, 1.6, 0.0, 0.3]    # kWh produced this hour
    load = [0.6, 0.6, 1.5, 1.3]  # kWh used this hour

    for house, p, l in zip(houses, pv, load):
        order = house.make_order(p, l, floor, ceiling)
        print(order)
