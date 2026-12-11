# Smart Grid — Prosumer Community Simulator

Course project for **Smart Grid**. A simulator for a self-sustainable prosumer
community of ~100 prosumers that balance their energy needs over 24+ time steps,
with blockchain-backed trade settlement and a regulator that nudges prosumer
behaviour toward a chosen community objective.

## Overview

Each prosumer tries to balance its energy imbalance through **three sequential
steps**:

1. **Self-balancing** — use own PV generation / storage first.
2. **Self-organized (bilateral) negotiation** — trade the remaining imbalance
   directly with other prosumers, deciding *how much*, *at what price*, and
   *with whom*.
3. **Local market via a load aggregator** — whatever cannot be balanced
   bilaterally is cleared on the local market with a quantity and a price.

Every agreed transaction (bilateral or market) is recorded on a **blockchain**.

### Players

| Player | Role |
|--------|------|
| Prosumer (×~100) | Produces (rooftop PV) and consumes; trades its imbalance across the 3 steps. |
| Load aggregator | Runs the local market that clears residual imbalances. |
| Regulator | Sets a community objective and enforces rules/incentives to steer prosumers toward it. |
| Miners / validators (≥10) | Mine or validate blocks that settle transactions. |

### Building blocks

- **PV generation** — forecast rooftop PV output per prosumer per time step.
- **Price forecast** — forecast reference prices used in trading decisions.
- **Community** — the community setup and energy-balancing logic.
- **Negotiation** — self-organized bilateral trading (price-sorted matching).
- **Market** — local market clearing via the load aggregator (price-ranked matching).
- **Blockchain** — block creation + consensus (Proof-of-Work with a 3-leading-zero
  difficulty target, e.g. `0003abef...`, or Proof-of-Stake).

## Objective & regulator strategy

> **TODO (group decision):** state the single community objective (e.g. maximize
> community profit, maximize renewable usage, maximize self-organized trading, …)
> and the rules used to enforce it (rewards, trade bans for a step, eviction, …).

## Assumptions

> **TODO:** list modelling assumptions (time resolution, number of prosumers,
> PV/consumption profiles, consensus mechanism, number of miners/validators, …).

## Project requirements (from the brief)

- ~100 prosumers, each balancing via the 3 steps above.
- At each step a prosumer decides: imbalance quantity, price, and counterparty
  for bilateral trading; and quantity + price for the local market fallback.
- A regulator objective plus enforcement rules.
- Every agreed transaction settled on a blockchain (PoW target = 3 leading zeros,
  or PoS). **≥ 10 miners/validators.**
- Simulation runs for **≥ 24 time steps** (the time scale sets PV / price resolution).
- Matching can be a simple price sort (cheapest-first) rather than a full optimization.
- Everything runs in-process — no real TCP/IP/UDP communication required.

## Project structure

```
smart-grid-prosumer-community/
├── src/
│   ├── pv_generation/    # rooftop PV forecast
│   ├── price_forecast/   # reference price forecast
│   ├── community/        # community setup + self-balancing
│   ├── negotiation/      # self-organized bilateral trading
│   ├── market/           # local market via load aggregator
│   └── blockchain/       # block creation + consensus (PoW/PoS)
├── data/                 # input profiles / generated data
├── results/              # simulation outputs, plots
├── docs/                 # notes, mathematical models
└── slides/               # final presentation (< 10 slides)
```

## Setup

> Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Running

> **TODO:** fill in once the entry point exists, e.g.

```bash
python -m src.main --prosumers 100 --steps 24
```

## Submission

- Slides (< 10) + source code in a single zip to the course "elaborati", due **8 Jan 2027**.
- A live run demonstration is required in the final presentation.
