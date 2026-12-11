"""Self-organized P2P trading (Huang L2, step 2 of the balancing procedure).

Round 1: prosumers trade with neighbours at the same bus.
Round 2: what is left trades inside each social circle.
Matching uses simple sorting, as the professor's hint suggests:
the highest bid buys first, from the cheapest seller first.
"""

EPS = 1e-9  # tiny number: below this we treat a quantity as zero


def match(orders):
    """Match buy and sell orders inside ONE group by sorting.

    Each order is a dictionary made by Prosumer.make_order().
    The "qty" of each order goes down as it trades, so after this
    function the orders show what is still left.
    Returns a list of deals.
    """
    buyers = [o for o in orders if o["side"] == "buy"]
    sellers = [o for o in orders if o["side"] == "sell"]
    buyers.sort(key=lambda o: o["price"], reverse=True)  # highest bid first
    sellers.sort(key=lambda o: o["price"])                # cheapest ask first

    deals = []
    for b in buyers:
        for s in sellers:
            if b["qty"] <= EPS:
                break                   # this buyer is satisfied
            if s["qty"] <= EPS:
                continue                # this seller is empty, try the next one
            if s["price"] > b["price"]:
                break                   # too expensive, and the rest cost even more
            q = min(b["qty"], s["qty"])
            price = (s["price"] + b["price"]) / 2   # meet in the middle
            deals.append({
                "seller": s["id"],
                "buyer": b["id"],
                "kwh": round(q, 3),
                "price": round(price, 4),
            })
            b["qty"] = round(b["qty"] - q, 6)
            s["qty"] = round(s["qty"] - q, 6)
    return deals


def group_by(orders, key):
    """Put orders into groups that share the same value of `key`
    (for example the same bus, or the same social circle)."""
    groups = {}
    for o in orders:
        groups.setdefault(o[key], []).append(o)
    return groups


def p2p_trading(orders):
    """Run round 1 (same bus) and round 2 (same social circle).

    Returns (deals, leftovers): all P2P deals, and the orders that
    still have energy to sell or buy (they go to the local market).
    """
    deals = []
    for key in ["bus", "circle"]:
        still_open = [o for o in orders if o["qty"] > EPS]
        for group in group_by(still_open, key).values():
            for d in match(group):
                d["round"] = key
                deals.append(d)
    leftovers = [o for o in orders if o["qty"] > EPS]
    return deals, leftovers


if __name__ == "__main__":
    # Demo: the example from our lesson, plus one seller at another bus
    orders = [
        {"id": 1, "bus": 1, "circle": 1, "side": "sell", "qty": 1.0, "price": 0.12},  # S1
        {"id": 2, "bus": 1, "circle": 3, "side": "sell", "qty": 2.0, "price": 0.15},  # S2
        {"id": 3, "bus": 1, "circle": 4, "side": "sell", "qty": 1.5, "price": 0.20},  # S3
        {"id": 4, "bus": 1, "circle": 1, "side": "buy", "qty": 2.0, "price": 0.18},   # B1
        {"id": 5, "bus": 1, "circle": 5, "side": "buy", "qty": 0.5, "price": 0.22},   # B2
        {"id": 6, "bus": 1, "circle": 2, "side": "buy", "qty": 1.5, "price": 0.13},   # B3
        {"id": 7, "bus": 2, "circle": 2, "side": "sell", "qty": 1.0, "price": 0.11},  # S7, B3's friend
    ]

    deals, leftovers = p2p_trading(orders)

    print("DEALS:")
    for d in deals:
        print(d)
    print("\nLEFTOVERS (go to the local market):")
    for o in leftovers:
        print(o["id"], o["side"], o["qty"], "kWh at", o["price"])
