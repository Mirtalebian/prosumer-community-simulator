"""Community setup: create the 100 prosumers and save them to data/community.csv.

Each prosumer gets (team plan):
  id      0..99 (same ids as the PV file)
  bus     grid connection point, used in P2P round 1 (Huang L2)
  circle  social circle 1..5, used in P2P round 2 (Huang L2)
  mu      attitude toward money, 0 = relaxed, 1 = greedy (Huang L2)
  kwp     rooftop PV size in kWp, 0..6 (0 = no PV)

A fixed seed makes the community the same on every run.
Run from the repo root: python -m src.community.community
"""

import csv
import random
from pathlib import Path

from src.community.prosumer import Prosumer

N_PROSUMERS = 100
N_BUSES = 10      # ASSUMPTION: 10 buses (feeders), 10 houses each
N_CIRCLES = 5     # Huang L2
MAX_KWP = 6.0     # team plan: roof size between 0 and 6 kWp
SEED = 42

COLUMNS = ["id", "bus", "circle", "mu", "kwp"]
CSV_PATH = Path(__file__).resolve().parents[2] / "data" / "community.csv"


def build_community(n=N_PROSUMERS, n_buses=N_BUSES, seed=SEED):
    """Return a list of n prosumer rows (dicts with COLUMNS)."""
    rng = random.Random(seed)
    rows = []
    for pid in range(n):
        rows.append({
            "id": pid,
            "bus": pid % n_buses + 1,                     # ASSUMPTION: houses spread evenly over buses
            "circle": rng.randint(1, N_CIRCLES),          # ASSUMPTION: circles drawn at random
            "mu": round(rng.uniform(0, 1), 2),            # ASSUMPTION: uniform attitude
            "kwp": round(rng.uniform(0, MAX_KWP), 1),     # ASSUMPTION: uniform roof size
        })
    return rows


def save_csv(rows, path=CSV_PATH):
    """Write the rows to a CSV file with columns id, bus, circle, mu, kwp."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def load_prosumers(path=CSV_PATH):
    """Read the CSV back as a list of Prosumer objects."""
    with open(path, newline="") as f:
        return [
            Prosumer(pid=int(r["id"]), bus=int(r["bus"]), circle=int(r["circle"]),
                     kwp=float(r["kwp"]), mu=float(r["mu"]))
            for r in csv.DictReader(f)
        ]


if __name__ == "__main__":
    rows = build_community()
    save_csv(rows)
    print(f"Saved {len(rows)} prosumers to {CSV_PATH}")
    for r in rows[:5]:
        print(r)
