"""Quick checks for src/community/community.py. Run from the repo root with: python -m pytest"""
from src.community.community import (
    COLUMNS, N_BUSES, build_community, load_prosumers, save_csv,
)


def test_100_prosumers_with_ids_0_to_99():
    rows = build_community()
    assert [r["id"] for r in rows] == list(range(100))


def test_values_in_range():
    for r in build_community():
        assert 1 <= r["bus"] <= N_BUSES
        assert 1 <= r["circle"] <= 5
        assert 0 <= r["mu"] <= 1
        assert 0 <= r["kwp"] <= 6


def test_same_seed_same_community():
    assert build_community() == build_community()
    assert build_community(seed=1) != build_community(seed=2)


def test_csv_round_trip(tmp_path):
    rows = build_community()
    path = tmp_path / "community.csv"
    save_csv(rows, path)
    assert path.read_text().splitlines()[0] == ",".join(COLUMNS)
    prosumers = load_prosumers(path)
    assert len(prosumers) == 100
    assert prosumers[7].pid == 7 and prosumers[7].kwp == rows[7]["kwp"]
